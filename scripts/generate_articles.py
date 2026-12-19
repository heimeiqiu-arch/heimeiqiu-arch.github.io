#!/usr/bin/env python3
"""Generate a researched batch of Chinese Hugo articles using the OpenAI Responses API."""
import datetime as dt
import difflib
import json
import os
import re
import sys
import time
import urllib.error
import urllib.request
from pathlib import Path
from urllib.parse import unquote
from zoneinfo import ZoneInfo

API_URL = "https://api.openai.com/v1/responses"
MODEL = os.getenv("OPENAI_MODEL", "gpt-6-luna")
COUNT = int(os.getenv("DAILY_ARTICLE_COUNT", "50"))
CONTENT_ROOT = Path("content")
POSTS_ROOT = CONTENT_ROOT / "posts"
OUTPUT_DIR = POSTS_ROOT / "中文"
OUTPUT_URL_PREFIX = "/posts/中文/"
MIN_CHINESE_CHARS = 2100

HAN = re.compile(r"[\u3400-\u4dbf\u4e00-\u9fff]")
SLUG = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")
H2_HEADING = re.compile(r"(?m)^##\s+\S")
INTERNAL_LINK = re.compile(r"(?<!!)\[([^\]]+)\]\((/[^)\s]+)\)")
EXTERNAL_HTTPS_LINK = re.compile(r"\[[^\]]+\]\(https://[^)\s]+\)")
INVISIBLE_CHARS = re.compile(
    r"[\u200b\u200c\u200e\u200f\u202a-\u202e\u2060-\u2069\ufeff]"
    r"|[\U000e0000-\U000e007f]"
)
AI_BANNED_PHRASES = (
    "随着",
    "在当今",
    "本文将深入探讨",
    "总而言之",
    "综上所述",
    "毫无疑问",
    "显而易见",
    "赋能",
    "保驾护航",
    "无缝衔接",
    "一站式",
    "闭环",
)


def response_text(payload):
    """Extract output_text from an OpenAI Responses API payload."""
    for item in payload.get("output", []):
        if item.get("type") != "message":
            continue
        for part in item.get("content", []):
            if part.get("type") == "output_text":
                return part.get("text", "")
    raise RuntimeError("The model response did not contain output text.")


def call_api(prompt, max_tokens):
    """Call the OpenAI Responses API with retries and return parsed JSON."""
    api_key = os.environ.get("OPENAI_API_KEY")
    if not api_key:
        raise RuntimeError("OPENAI_API_KEY is missing. Add it as a GitHub Actions repository secret.")
    request_body = {
        "model": MODEL,
        "input": prompt,
        "tools": [{"type": "web_search", "search_context_size": "medium"}],
        "tool_choice": "required",
        "include": ["web_search_call.action.sources"],
        "text": {"format": {"type": "json_object"}},
        "max_output_tokens": max_tokens,
        "store": False,
    }
    encoded = json.dumps(request_body, ensure_ascii=False).encode("utf-8")
    request = urllib.request.Request(
        API_URL,
        data=encoded,
        headers={
            "Authorization": "Bearer " + api_key,
            "Content-Type": "application/json",
        },
        method="POST",
    )
    for attempt in range(5):
        try:
            with urllib.request.urlopen(request, timeout=600) as response:
                data = json.loads(response.read().decode("utf-8"))
            if data.get("status") == "incomplete":
                raise RuntimeError("Model response was incomplete; increase output budget or retry.")
            return json.loads(response_text(data))
        except urllib.error.HTTPError as error:
            message = error.read().decode("utf-8", errors="replace")[:1000]
            if error.code in (429, 500, 502, 503, 504) and attempt < 4:
                time.sleep(min(60, 2 ** (attempt + 1)))
                continue
            raise RuntimeError(f"OpenAI API returned HTTP {error.code}: {message}") from error
        except urllib.error.URLError as error:
            if attempt < 4:
                time.sleep(min(60, 2 ** (attempt + 1)))
                continue
            raise RuntimeError(f"Could not reach OpenAI API: {error}") from error
    raise RuntimeError("OpenAI API retries exhausted.")


def unquote_yaml_scalar(value):
    """Strip surrounding YAML quotes and unescape basic quoted characters."""
    value = value.strip()
    if len(value) >= 2 and (
        (value[0] == '"' and value[-1] == '"')
        or (value[0] == "'" and value[-1] == "'")
    ):
        inner = value[1:-1]
        if value[0] == '"':
            inner = inner.replace('\\"', '"').replace("\\\\", "\\")
        return inner.strip()
    return value


def extract_frontmatter(text):
    """Return frontmatter scalar fields from a Hugo Markdown document."""
    if not text.startswith("---"):
        return {}
    parts = re.split(r"(?m)^---\s*$", text, maxsplit=2)
    if len(parts) < 3:
        return {}
    fields = {}
    for line in parts[1].splitlines():
        match = re.match(r"^(title|slug|url)\s*:\s*(.+?)\s*$", line)
        if match:
            fields[match.group(1)] = unquote_yaml_scalar(match.group(2))
    return fields


def normalize_url(url):
    """Normalize an internal Hugo URL to leading/trailing slash form without query/fragment."""
    clean = unquote(url.strip()).split("#", 1)[0].split("?", 1)[0]
    if not clean.startswith("/"):
        clean = "/" + clean
    if not clean.endswith("/") and "." not in Path(clean).name:
        clean += "/"
    return clean


def resolve_page_url(path, fields):
    """Compute the published Hugo URL for a Markdown file under content/."""
    if fields.get("url"):
        return normalize_url(fields["url"])
    rel = path.relative_to(CONTENT_ROOT)
    if path.name == "_index.md":
        parent = rel.parent.as_posix()
        return "/" if parent == "." else normalize_url("/" + parent)
    slug = fields.get("slug") or path.stem
    parent = rel.parent.as_posix()
    return normalize_url("/" + (f"{parent}/{slug}" if parent != "." else slug))


def is_zh_link_candidate(path):
    """Return True if a page is suitable as a Chinese internal link target."""
    rel = path.relative_to(CONTENT_ROOT).parts
    if rel[0] == "guides":
        return path.name != "_index.md"
    return len(rel) >= 2 and rel[0] == "posts" and rel[1].startswith("中文")


def read_existing():
    """Index existing posts and guides, tracking titles, slugs, and published Hugo URLs."""
    items, slugs, valid_urls, slug_to_urls = [], set(), set(), {}
    valid_urls.update({
        "/", "/posts/", "/guides/", "/about/", "/disclaimer/",
        "/disclosures/", "/privacy/", "/terms/", "/archives/", "/search/",
    })
    for path in sorted(CONTENT_ROOT.rglob("*.md")):
        raw = path.read_text(encoding="utf-8", errors="replace")
        fields = extract_frontmatter(raw)
        url = resolve_page_url(path, fields)
        valid_urls.add(url)
        if path.name == "_index.md":
            continue
        slug = fields.get("slug") or path.stem
        slugs.add(slug)
        slug_to_urls.setdefault(slug, []).append(url)
        title = fields.get("title", "")
        if title:
            items.append({
                "title": title,
                "slug": slug,
                "url": url,
                "zh_linkable": is_zh_link_candidate(path),
            })
    return items, slugs, valid_urls, slug_to_urls


def normalize_title_for_similarity(title):
    """Strip common Chinese SEO boilerplate suffixes before comparing title similarity."""
    cleaned = re.sub(
        r"(?:怎么办|怎么解决|如何处理|如何排查|排查指南|完整指南|处理指南|操作指南|指南|教程|全攻略)",
        "",
        title.lower(),
    )
    return re.sub(r"[\W_]+", "", cleaned)


def similarity(a, b):
    """Compute normalized character/bigram similarity between two titles."""
    compact_a = normalize_title_for_similarity(a)
    compact_b = normalize_title_for_similarity(b)
    if not compact_a or not compact_b:
        return 0.0
    sequence = difflib.SequenceMatcher(None, compact_a, compact_b).ratio()

    def grams(value):
        return {value[i:i + 2] for i in range(max(0, len(value) - 1))}

    ga, gb = grams(compact_a), grams(compact_b)
    overlap = len(ga & gb) / max(1, len(ga | gb))
    return max(sequence, overlap)


def closest_titles(topic, existing, limit=12):
    """Return top related Chinese/guide pages with their verified Hugo URLs."""
    zh_items = [item for item in existing if item.get("zh_linkable")]
    return sorted(zh_items, key=lambda item: similarity(topic, item["title"]), reverse=True)[:limit]


def clean_invisible_chars(text):
    """Remove zero-width, directional override, and tag characters while keeping normal text."""
    return INVISIBLE_CHARS.sub("", text)


def clean_title(title):
    """Normalize title whitespace and strip accidental trailing ' 指南' artifacts."""
    title = clean_invisible_chars(str(title)).strip()
    title = re.sub(r"\s{2,}", " ", title)
    title = re.sub(r"([？?！!。])\s+指南$", r"\1", title)
    return title.strip()


def clean_description(description):
    """Normalize meta description whitespace and invisible characters."""
    desc = clean_invisible_chars(str(description)).strip()
    return re.sub(r"\s+", " ", desc)


def strip_duplicate_h1(body, title):
    """Remove a leading Markdown H1 if the model repeated the article title at top of body."""
    lines = body.lstrip().splitlines()
    if lines and re.match(r"^#\s+\S", lines[0]):
        heading_text = lines[0].lstrip("#").strip()
        if similarity(heading_text, title) >= 0.55:
            return "\n".join(lines[1:]).lstrip()
    return body


def validate_and_fix_internal_links(body, valid_urls, slug_to_urls):
    """Ensure every internal Markdown link resolves to a known Hugo URL; repair or unwrap broken ones."""
    def replace_link(match):
        anchor_text, raw_target = match.group(1), match.group(2)
        base, frag = (raw_target.split("#", 1) + [""])[:2]
        if base.startswith("/images/") or Path(base).suffix.lower() in {
            ".png", ".jpg", ".jpeg", ".webp", ".svg", ".pdf", ".xml", ".json"
        }:
            return match.group(0)
        norm = normalize_url(base)
        if norm in valid_urls:
            suffix = f"#{frag}" if frag else ""
            return f"[{anchor_text}]({norm}{suffix})"
        stem = norm.strip("/").split("/")[-1]
        candidates = slug_to_urls.get(stem, [])
        zh_candidates = [c for c in candidates if "/posts/中文" in c or c.startswith("/guides/")]
        resolved = zh_candidates[0] if len(zh_candidates) == 1 else (candidates[0] if len(candidates) == 1 else None)
        if resolved:
            suffix = f"#{frag}" if frag else ""
            return f"[{anchor_text}]({resolved}{suffix})"
        # Unresolvable internal path: keep anchor text as plain prose rather than shipping a 404 link.
        return anchor_text

    return INTERNAL_LINK.sub(replace_link, body)


def make_topics(existing, slugs, valid_urls):
    """Plan COUNT unique Chinese article topics avoiding overlap with existing posts."""
    zh_titles = [item for item in existing if item.get("zh_linkable")]
    titles = "\n".join(f"- {row['title']} ({row['url']})" for row in zh_titles)
    prompt = f"""你是 CBPayments 中文内容策划。先联网研究近期公开信息和真实用户问题，再规划今天的 {COUNT} 个中文长文选题。
业务范围：严格聚焦虚拟卡（虚拟信用卡、虚拟借记卡、预充值/可续充虚拟卡、一次性/临时卡、企业费控虚拟卡、加密关联虚拟卡）及跨境刷卡消费排障（3DS 验证、AVS 账单地址、预授权冻结 Pending、外币交易费与 DCC、多币种卡、订阅防续费与免费试用隔离、Apple Pay/Google Wallet 绑卡、海外广告与 AI/SaaS 订阅刷卡失败排查）。
严禁选题：禁止生成 Stripe/商户端 API/Webhook/SDK 开发文档、国际电汇/ACH/Fedwire/SWIFT/SEPA/P2P 汇款、平台卖家/房东/创作者打款提现、零售/游戏点卡礼品卡兑换码、以及非支付类跨境电商运营（选品/商标/库存/售后等）文章。
核心原则：只做对读者真正有用、有差异化场景或实操价值的页面；严禁为了占词拆分同义页、严禁只换品牌或地区复制同一套结构、严禁重复已有文章。

已有中文文章和指南（标题与路径）：
{titles}

请按以下要求：
1. 输出 JSON 对象，格式为 {{ "topics": [{{"title":"...","primary_keyword":"...","search_intent":"...","slug":"english-kebab-case","category":"数字服务或数字广告或线上支付或企业支付"}}]}}。
2. 必须刚好给出 {COUNT} 个题目，每篇解决不同的具体问题、账单状态、报错原因或企业结算流程。
3. 搜索意图要覆盖购买前评估、报错排障、账单与退款核对、企业财务对账与风控等不同阶段。
4. 选题须有公开可靠来源可核实；不编造搜索量、趋势或官方规则。
5. 标题用自然简体中文，问句标题末尾不要硬拼接“ 指南”两字；slug 用小写英文字母和连字符，且彼此唯一。
6. 不要生成文章正文，只返回合法 JSON。"""
    result = call_api(prompt, 12000)
    topics = result.get("topics")
    if not isinstance(topics, list) or len(topics) != COUNT:
        raise RuntimeError(f"Topic planner returned {len(topics) if isinstance(topics, list) else 0} topics; expected {COUNT}.")
    seen_slugs, seen_titles = set(), []
    for index, topic in enumerate(topics):
        slug = str(topic.get("slug", "")).strip()
        title = clean_title(topic.get("title", ""))
        topic["slug"] = slug
        topic["title"] = title
        target_url = normalize_url(OUTPUT_URL_PREFIX + slug)
        if not SLUG.fullmatch(slug) or slug in seen_slugs or slug in slugs or target_url in valid_urls:
            raise RuntimeError(f"Topic {index + 1} has an invalid or duplicate slug: {slug}")
        if not title or any(similarity(title, old) >= 0.78 for old in seen_titles):
            raise RuntimeError(f"Topic {index + 1} is too similar to another topic in this batch: {title}")
        if any(similarity(title, item["title"]) >= 0.80 for item in zh_titles):
            raise RuntimeError(f"Topic repeats an existing Chinese article: {title}")
        seen_slugs.add(slug)
        seen_titles.append(title)
    return topics


def make_article(topic, existing, valid_urls, slug_to_urls):
    """Research, draft, clean, and validate a single Chinese Hugo article."""
    nearby = closest_titles(topic["title"], existing, limit=12)
    internal = "\n".join(f"- {row['title']}: {row['url']}" for row in nearby)
    banned_list = "、".join(AI_BANNED_PHRASES)
    prompt = f"""你是负责 CBPayments 中文网站的资深技术与支付编辑。联网检索官方资料并写出这篇文章，主题为：{topic['title']}
主要搜索词：{topic['primary_keyword']}
读者意图：{topic['search_intent']}
建议分类：{topic['category']}

可用于自然内链的现有页面（只能原样使用下面给出的完整路径，只选真正相关的 1 至 3 个，切勿自己编造或改写路径）：
{internal}

输出 JSON 对象，字段为：
{{"description":"搜索摘要","tags":["标签1","标签2"],"categories":["分类"],"body":"完整 Markdown 正文"}}

写作与质量要求（请严格遵守）：
1. 内容深度与结构：正文至少 2400 个汉字（不含标题、链接、标点），目标 2500 至 3400 个汉字，务必达到 2200 个汉字以上。正文不要重复输出一级标题（`#`），直接从正文开头写起，至少使用 3 个二级标题（`##`），按需要配合三级标题（`###`）、对比表格或核对清单。
2. 答案前置与具体细节：第一段直接给出明确结论、核心判断依据和适用边界，帮助读者立刻知道下一步怎么查、怎么处理；正文用具体的状态名称、账单字段、处理时限、核对步骤和决策条件撑起篇幅，禁止靠重复同义句或空泛提醒凑字数。
3. 去 AI 味与自然中文表达：
   - 禁止起跑式铺垫：不要写“随着……的发展”“在当今数字化时代”“本文将深入探讨……”“接下来让我们一起看看”等开场废话。
   - 禁用空洞套话与高频 AI 词：{banned_list}、显著提升、不可或缺、至关重要、痛点。
   - 禁用假对比与公式化节奏：不要动辄写“不是 X，而是 Y”“不仅……更是……”；不要全篇都用“1. **四字标题：** 说明”这种机械加粗列表，正文以连贯自然段落为主，只在真实清单或步骤处使用列表；少用破折号 `——`；不写客服腔收尾。
   - 保留准确限定：区分“已确认的规则”和“可能原因”，只写有公开来源支撑的内容；不得伪造亲测、用户评价、费率数字或官方政策。
4. 来源与内链规范：
   - 结合联网查到的可核实事实，在正文相关段落放入至少 3 个 Markdown 外部来源链接（`https://`），优先引用支付网络、银行、SaaS 官方文档或监管机构页面，并注明时效或地区差异。
   - 仅当上文列出的现有页面真正相关时，原样引用其中的完整相对路径作为内链；不要自行拼接 `/posts/slug/`。
5. 品牌与合规边界：与 CBPayments 的联系只在自然相关时出现（仅描述为虚拟卡服务），不能承诺一定通过、保证获批或规避平台风控；不要在正文尾部堆叠重复的免责套话（网站模板已带全局免责声明）。
6. 元数据要求：使用简体中文。description 用 60 至 120 个中文字准确概括文章解决什么问题、包含哪些核对步骤；tags 给 3 到 6 个贴合检索意图的中文/英文词；只返回合法 JSON，不加代码围栏或 JSON 外解释。"""
    result = call_api(prompt, 8000)
    body = clean_invisible_chars(str(result.get("body", ""))).strip()
    body = strip_duplicate_h1(body, topic["title"])
    body = validate_and_fix_internal_links(body, valid_urls, slug_to_urls)

    chinese_count = len(HAN.findall(body))
    ext_links = EXTERNAL_HTTPS_LINK.findall(body)
    if chinese_count < MIN_CHINESE_CHARS:
        raise RuntimeError(f"{topic['slug']} is only {chinese_count} Chinese characters (minimum {MIN_CHINESE_CHARS}).")
    if len(H2_HEADING.findall(body)) < 2:
        raise RuntimeError(f"{topic['slug']} has fewer than 2 H2 headings.")
    if len(ext_links) < 3:
        raise RuntimeError(f"{topic['slug']} has fewer than 3 cited HTTPS source links.")

    description = clean_description(result.get("description", ""))
    tags = result.get("tags")
    categories = result.get("categories") or [topic["category"]]
    if not description or not isinstance(tags, list) or not tags:
        raise RuntimeError(f"{topic['slug']} is missing SEO description or tags.")
    if topic["slug"] in {item["slug"] for item in existing}:
        raise RuntimeError(f"Slug already exists: {topic['slug']}")
    if any(similarity(topic["title"], item["title"]) >= 0.80 for item in existing if item.get("zh_linkable")):
        raise RuntimeError(f"Article title duplicates an existing page: {topic['title']}")

    date = dt.datetime.now(ZoneInfo("Asia/Shanghai")).replace(
        hour=0, minute=0, second=0, microsecond=0
    )
    quote = lambda value: json.dumps(str(value), ensure_ascii=False)
    clean_tags = [str(tag).strip() for tag in tags if str(tag).strip()][:8]
    clean_cats = [str(cat).strip() for cat in categories if str(cat).strip()][:3] or [topic["category"]]
    front = [
        "---",
        f"title: {quote(topic['title'])}",
        f"date: {date.isoformat()}",
        f"slug: {quote(topic['slug'])}",
        f"description: {quote(description)}",
        "tags:",
        *[f"  - {quote(tag)}" for tag in clean_tags],
        "draft: false",
        "categories:",
        *[f"  - {quote(category)}" for category in clean_cats],
        "---",
        "",
    ]
    return "\n".join(front) + body + "\n", chinese_count


def main():
    """Run daily Chinese article planning, generation, validation, and output."""
    if COUNT < 1 or COUNT > 50:
        raise RuntimeError("DAILY_ARTICLE_COUNT must be between 1 and 50.")
    existing, slugs, valid_urls, slug_to_urls = read_existing()
    topics = make_topics(existing, slugs, valid_urls)
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    accepted = []
    for index, topic in enumerate(topics):
        path = OUTPUT_DIR / f"{topic['slug']}.md"
        if path.exists():
            raise RuntimeError(f"Output file already exists: {path}")
        article, chinese_count = make_article(topic, existing + accepted, valid_urls, slug_to_urls)
        path.write_text(article, encoding="utf-8")
        new_url = normalize_url(OUTPUT_URL_PREFIX + topic["slug"])
        valid_urls.add(new_url)
        slug_to_urls.setdefault(topic["slug"], []).append(new_url)
        accepted.append({
            "title": topic["title"],
            "slug": topic["slug"],
            "url": new_url,
            "zh_linkable": True,
        })
        print(f"Generated {index + 1}/{COUNT}: {topic['title']} ({chinese_count} Chinese characters)")
        time.sleep(1)
    print(f"Generated {len(accepted)} researched articles in {OUTPUT_DIR}.")


if __name__ == "__main__":
    try:
        main()
    except Exception as error:
        print(f"Article generation stopped: {error}", file=sys.stderr)
        sys.exit(1)
