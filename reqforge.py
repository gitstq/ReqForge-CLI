#!/usr/bin/env python3
"""
🚀 ReqForge-CLI - Lightweight Terminal HTTP Request Intelligent Testing & Mock Engine
轻量级终端HTTP请求智能测试与Mock引擎

Zero Dependencies, Pure Python 3.8+, Cross-Platform
"""

import argparse
import json
import re
import sys
import time
import urllib.request
import urllib.parse
import urllib.error
import ssl
import random
import string
import os
from datetime import datetime
from typing import Dict, List, Any, Optional, Tuple

__version__ = "1.0.0"
__author__ = "ReqForge Team"

# ═══════════════════════════════════════════════════════════════
# 🎨 Terminal Colors & Styling
# ═══════════════════════════════════════════════════════════════
class Colors:
    RESET = '\033[0m'
    BOLD = '\033[1m'
    DIM = '\033[2m'
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    MAGENTA = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BG_GREEN = '\033[42m'
    BG_RED = '\033[41m'
    BG_YELLOW = '\033[43m'
    BG_BLUE = '\033[44m'

class Icons:
    ROCKET = '🚀'
    FIRE = '🔥'
    CHECK = '✅'
    CROSS = '❌'
    WARNING = '⚠️'
    INFO = 'ℹ️'
    STAR = '⭐'
    GEAR = '⚙️'
    TIMER = '⏱️'
    CHART = '📊'
    LOCK = '🔒'
    KEY = '🔑'
    FILE = '📄'
    FOLDER = '📁'
    MAGIC = '✨'
    SPARKLES = '✨'
    TARGET = '🎯'
    SHIELD = '🛡️'
    ZAP = '⚡'
    HAMMER = '🔨'

# ═══════════════════════════════════════════════════════════════
# 🧠 Smart Mock Data Generator
# ═══════════════════════════════════════════════════════════════
class MockGenerator:
    """智能Mock数据生成器"""

    FIRST_NAMES = ["Alice", "Bob", "Charlie", "Diana", "Eve", "Frank", "Grace", "Henry",
                   "Ivy", "Jack", "Kate", "Leo", "Mia", "Noah", "Olivia", "Paul",
                   "Quinn", "Rachel", "Sam", "Tina", "Uma", "Victor", "Wendy", "Xander",
                   "Yara", "Zack", "张伟", "李娜", "王强", "刘洋", "陈静", "杨帆"]

    LAST_NAMES = ["Smith", "Johnson", "Williams", "Brown", "Jones", "Garcia", "Miller",
                  "Davis", "Rodriguez", "Martinez", "Hernandez", "Lopez", "Gonzalez",
                  "Wilson", "Anderson", "Thomas", "Taylor", "Moore", "Jackson", "Martin",
                  "Lee", "Park", "Kim", "Chen", "Wang", "Liu", "Zhang", "Li"]

    DOMAINS = ["example.com", "test.org", "demo.io", "sample.net", "mock.dev",
               "api.com", "service.io", "app.dev", "cloud.net", "data.org"]

    USER_AGENTS = [
        "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.0",
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.0",
        "Mozilla/5.0 (X11; Linux x86_64) AppleWebKit/537.0",
        "PostmanRuntime/7.32.0",
        "curl/7.88.1",
        "python-requests/2.31.0"
    ]

    @classmethod
    def generate(cls, schema: Dict[str, Any]) -> Any:
        """根据JSON Schema生成Mock数据"""
        if not schema:
            return {}

        schema_type = schema.get("type", "object")

        if schema_type == "object":
            result = {}
            properties = schema.get("properties", {})
            for key, prop_schema in properties.items():
                result[key] = cls.generate(prop_schema)
            return result

        elif schema_type == "array":
            item_schema = schema.get("items", {})
            count = schema.get("minItems", 1)
            return [cls.generate(item_schema) for _ in range(count)]

        elif schema_type == "string":
            return cls._generate_string(schema)

        elif schema_type == "integer":
            return cls._generate_integer(schema)

        elif schema_type == "number":
            return cls._generate_number(schema)

        elif schema_type == "boolean":
            return random.choice([True, False])

        return None

    @classmethod
    def _generate_string(cls, schema: Dict) -> str:
        fmt = schema.get("format", "")
        enum = schema.get("enum", [])

        if enum:
            return random.choice(enum)

        if fmt == "email":
            name = random.choice(cls.FIRST_NAMES).lower()
            domain = random.choice(cls.DOMAINS)
            return f"{name}@{domain}"

        elif fmt == "date":
            year = random.randint(2020, 2025)
            month = random.randint(1, 12)
            day = random.randint(1, 28)
            return f"{year}-{month:02d}-{day:02d}"

        elif fmt == "date-time":
            date = cls._generate_string({"format": "date"})
            hour = random.randint(0, 23)
            minute = random.randint(0, 59)
            second = random.randint(0, 59)
            return f"{date}T{hour:02d}:{minute:02d}:{second:02d}Z"

        elif fmt == "uri" or fmt == "url":
            domain = random.choice(cls.DOMAINS)
            path = "".join(random.choices(string.ascii_lowercase, k=8))
            return f"https://{domain}/{path}"

        elif fmt == "uuid":
            parts = [
                "".join(random.choices(string.hexdigits.lower(), k=8)),
                "".join(random.choices(string.hexdigits.lower(), k=4)),
                "".join(random.choices(string.hexdigits.lower(), k=4)),
                "".join(random.choices(string.hexdigits.lower(), k=4)),
                "".join(random.choices(string.hexdigits.lower(), k=12))
            ]
            return "-".join(parts)

        elif "name" in str(schema.get("description", "")).lower():
            return random.choice(cls.FIRST_NAMES)

        else:
            min_len = schema.get("minLength", 5)
            max_len = schema.get("maxLength", min_len + 20)
            length = random.randint(min_len, max_len)
            return "".join(random.choices(string.ascii_letters + " ", k=length)).strip()

    @classmethod
    def _generate_integer(cls, schema: Dict) -> int:
        min_val = schema.get("minimum", 0)
        max_val = schema.get("maximum", 100)
        return random.randint(min_val, max_val)

    @classmethod
    def _generate_number(cls, schema: Dict) -> float:
        min_val = schema.get("minimum", 0.0)
        max_val = schema.get("maximum", 100.0)
        return round(random.uniform(min_val, max_val), 2)

    @classmethod
    def from_example(cls, example: Dict) -> Dict:
        """从示例数据推断Schema并生成Mock"""
        schema = cls._infer_schema(example)
        return cls.generate(schema)

    @classmethod
    def _infer_schema(cls, data: Any) -> Dict:
        if isinstance(data, dict):
            return {
                "type": "object",
                "properties": {k: cls._infer_schema(v) for k, v in data.items()}
            }
        elif isinstance(data, list):
            if data:
                return {"type": "array", "items": cls._infer_schema(data[0])}
            return {"type": "array", "items": {}}
        elif isinstance(data, str):
            return {"type": "string"}
        elif isinstance(data, int):
            return {"type": "integer"}
        elif isinstance(data, float):
            return {"type": "number"}
        elif isinstance(data, bool):
            return {"type": "boolean"}
        return {}

# ═══════════════════════════════════════════════════════════════
# 🌐 HTTP Request Engine
# ═══════════════════════════════════════════════════════════════
class RequestEngine:
    """HTTP请求引擎"""

    SUPPORTED_METHODS = ["GET", "POST", "PUT", "DELETE", "PATCH", "HEAD", "OPTIONS"]

    def __init__(self, timeout: int = 30, verify_ssl: bool = True):
        self.timeout = timeout
        self.verify_ssl = verify_ssl

    def request(self, method: str, url: str, **kwargs) -> Dict[str, Any]:
        """执行HTTP请求"""
        method = method.upper()
        if method not in self.SUPPORTED_METHODS:
            raise ValueError(f"不支持的HTTP方法: {method}")

        headers = kwargs.get("headers", {})
        data = kwargs.get("data")
        params = kwargs.get("params", {})

        # 构建URL参数
        if params:
            query = urllib.parse.urlencode(params)
            url = f"{url}?{query}" if "?" not in url else f"{url}&{query}"

        # 准备请求数据
        body = None
        if data and method in ["POST", "PUT", "PATCH"]:
            if isinstance(data, dict):
                body = json.dumps(data).encode('utf-8')
                if 'Content-Type' not in headers:
                    headers['Content-Type'] = 'application/json'
            else:
                body = data.encode('utf-8') if isinstance(data, str) else data

        # 创建请求
        req = urllib.request.Request(url, data=body, method=method)
        for key, value in headers.items():
            req.add_header(key, value)

        # SSL上下文
        ssl_context = ssl.create_default_context()
        if not self.verify_ssl:
            ssl_context.check_hostname = False
            ssl_context.verify_mode = ssl.CERT_NONE

        # 执行请求
        start_time = time.time()
        try:
            with urllib.request.urlopen(req, timeout=self.timeout, context=ssl_context) as resp:
                response_time = (time.time() - start_time) * 1000
                response_body = resp.read().decode('utf-8', errors='replace')

                # 尝试解析JSON
                try:
                    parsed_body = json.loads(response_body)
                except json.JSONDecodeError:
                    parsed_body = response_body

                return {
                    "status": resp.status,
                    "reason": resp.reason,
                    "headers": dict(resp.headers),
                    "body": parsed_body,
                    "raw_body": response_body,
                    "time_ms": round(response_time, 2),
                    "url": resp.url,
                    "success": 200 <= resp.status < 300
                }

        except urllib.error.HTTPError as e:
            response_time = (time.time() - start_time) * 1000
            body = e.read().decode('utf-8', errors='replace')
            try:
                parsed = json.loads(body)
            except:
                parsed = body

            return {
                "status": e.code,
                "reason": e.reason,
                "headers": dict(e.headers),
                "body": parsed,
                "raw_body": body,
                "time_ms": round(response_time, 2),
                "url": url,
                "success": False,
                "error": f"HTTP {e.code}: {e.reason}"
            }

        except Exception as e:
            return {
                "status": 0,
                "reason": str(e),
                "headers": {},
                "body": None,
                "raw_body": "",
                "time_ms": round((time.time() - start_time) * 1000, 2),
                "url": url,
                "success": False,
                "error": str(e)
            }

# ═══════════════════════════════════════════════════════════════
# 📊 Response Analyzer
# ═══════════════════════════════════════════════════════════════
class ResponseAnalyzer:
    """响应分析器"""

    @staticmethod
    def analyze(response: Dict[str, Any]) -> Dict[str, Any]:
        """分析响应数据"""
        analysis = {
            "performance": ResponseAnalyzer._analyze_performance(response),
            "structure": ResponseAnalyzer._analyze_structure(response),
            "security": ResponseAnalyzer._analyze_security(response),
            "suggestions": []
        }

        # 生成建议
        if response.get("time_ms", 0) > 1000:
            analysis["suggestions"].append("⚠️ 响应时间超过1秒，建议优化接口性能")

        if response.get("status") == 200 and not response.get("headers", {}).get("Cache-Control"):
            analysis["suggestions"].append("💡 建议添加Cache-Control响应头以优化缓存")

        if not response.get("headers", {}).get("X-Content-Type-Options"):
            analysis["suggestions"].append("🛡️ 建议添加X-Content-Type-Options: nosniff安全头")

        return analysis

    @staticmethod
    def _analyze_performance(response: Dict) -> Dict:
        time_ms = response.get("time_ms", 0)
        if time_ms < 100:
            rating = "优秀"
            color = Colors.GREEN
        elif time_ms < 500:
            rating = "良好"
            color = Colors.CYAN
        elif time_ms < 1000:
            rating = "一般"
            color = Colors.YELLOW
        else:
            rating = "较差"
            color = Colors.RED

        return {
            "response_time_ms": time_ms,
            "rating": rating,
            "color": color
        }

    @staticmethod
    def _analyze_structure(response: Dict) -> Dict:
        body = response.get("body")
        if isinstance(body, dict):
            return {
                "type": "JSON Object",
                "fields": len(body),
                "depth": ResponseAnalyzer._get_depth(body),
                "has_nested": ResponseAnalyzer._get_depth(body) > 1
            }
        elif isinstance(body, list):
            return {
                "type": "JSON Array",
                "items": len(body),
                "sample": body[0] if body else None
            }
        return {"type": "Text/Other", "length": len(str(body))}

    @staticmethod
    def _analyze_security(response: Dict) -> Dict:
        headers = response.get("headers", {})
        security_headers = {
            "Strict-Transport-Security": "HSTS",
            "X-Content-Type-Options": "MIME嗅探防护",
            "X-Frame-Options": "点击劫持防护",
            "Content-Security-Policy": "CSP",
            "X-XSS-Protection": "XSS防护"
        }

        present = []
        missing = []
        for header, desc in security_headers.items():
            if header in headers:
                present.append(f"{header} ({desc})")
            else:
                missing.append(f"{header} ({desc})")

        return {
            "present": present,
            "missing": missing,
            "score": len(present) / len(security_headers) * 100
        }

    @staticmethod
    def _get_depth(obj: Any, current_depth: int = 1) -> int:
        if not isinstance(obj, dict):
            return current_depth
        if not obj:
            return current_depth
        nested = [ResponseAnalyzer._get_depth(v, current_depth + 1)
                  for v in obj.values() if isinstance(v, (dict, list))]
        return max(nested) if nested else current_depth

# ═══════════════════════════════════════════════════════════════
# ⚡ Load Tester
# ═══════════════════════════════════════════════════════════════
class LoadTester:
    """压力测试器"""

    def __init__(self, engine: RequestEngine):
        self.engine = engine

    def run(self, method: str, url: str, concurrent: int = 10,
            requests: int = 100, **kwargs) -> Dict[str, Any]:
        """执行压力测试"""
        import threading

        results = []
        errors = []
        latencies = []
        completed = 0
        lock = threading.Lock()

        def worker():
            nonlocal completed
            for _ in range(requests // concurrent):
                try:
                    resp = self.engine.request(method, url, **kwargs)
                    with lock:
                        results.append(resp)
                        if resp.get("success"):
                            latencies.append(resp.get("time_ms", 0))
                        else:
                            errors.append(resp)
                        completed += 1
                except Exception as e:
                    with lock:
                        errors.append({"error": str(e)})
                        completed += 1

        start_time = time.time()
        threads = [threading.Thread(target=worker) for _ in range(concurrent)]
        for t in threads:
            t.start()
        for t in threads:
            t.join()

        total_time = time.time() - start_time

        if latencies:
            latencies.sort()
            p50 = latencies[len(latencies) // 2]
            p95 = latencies[int(len(latencies) * 0.95)]
            p99 = latencies[int(len(latencies) * 0.99)]
            avg = sum(latencies) / len(latencies)
        else:
            p50 = p95 = p99 = avg = 0

        return {
            "total_requests": requests,
            "successful": len(latencies),
            "failed": len(errors),
            "total_time_sec": round(total_time, 2),
            "rps": round(requests / total_time, 2) if total_time > 0 else 0,
            "latency": {
                "avg_ms": round(avg, 2),
                "p50_ms": round(p50, 2),
                "p95_ms": round(p95, 2),
                "p99_ms": round(p99, 2),
                "min_ms": round(min(latencies), 2) if latencies else 0,
                "max_ms": round(max(latencies), 2) if latencies else 0
            },
            "errors": errors[:5]  # 只显示前5个错误
        }

# ═══════════════════════════════════════════════════════════════
# 🖨️ Output Formatter
# ═══════════════════════════════════════════════════════════════
class OutputFormatter:
    """输出格式化器"""

    @staticmethod
    def print_banner():
        banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔══════════════════════════════════════════════════════════════╗
║  {Icons.ROCKET} ReqForge-CLI v{__version__} - HTTP Request Intelligent Engine   ║
║  轻量级终端HTTP请求智能测试与Mock引擎                        ║
╚══════════════════════════════════════════════════════════════╝
{Colors.RESET}"""
        print(banner)

    @staticmethod
    def print_response(response: Dict[str, Any]):
        status = response.get("status", 0)
        success = response.get("success", False)

        if success:
            status_color = Colors.GREEN
            icon = Icons.CHECK
        elif status >= 400:
            status_color = Colors.RED
            icon = Icons.CROSS
        else:
            status_color = Colors.YELLOW
            icon = Icons.WARNING

        print(f"\n{Colors.BOLD}{'─' * 60}{Colors.RESET}")
        print(f"{icon} {Colors.BOLD}响应状态:{Colors.RESET} {status_color}{status} {response.get('reason', '')}{Colors.RESET}")
        print(f"{Icons.TIMER} {Colors.BOLD}响应时间:{Colors.RESET} {Colors.CYAN}{response.get('time_ms', 0)} ms{Colors.RESET}")
        print(f"{Icons.TARGET} {Colors.BOLD}请求URL:{Colors.RESET} {response.get('url', '')}")

        # Headers
        print(f"\n{Colors.BOLD}{Icons.GEAR} 响应头:{Colors.RESET}")
        for key, value in response.get("headers", {}).items():
            print(f"  {Colors.DIM}{key}:{Colors.RESET} {value}")

        # Body
        body = response.get("body")
        if body:
            print(f"\n{Colors.BOLD}{Icons.FILE} 响应体:{Colors.RESET}")
            if isinstance(body, (dict, list)):
                print(OutputFormatter._format_json(body))
            else:
                text = str(body)
                if len(text) > 2000:
                    text = text[:2000] + f"\n{Colors.DIM}... (已截断，共 {len(str(body))} 字符){Colors.RESET}"
                print(text)

        print(f"{Colors.BOLD}{'─' * 60}{Colors.RESET}")

    @staticmethod
    def print_analysis(analysis: Dict[str, Any]):
        perf = analysis.get("performance", {})
        struct = analysis.get("structure", {})
        sec = analysis.get("security", {})

        print(f"\n{Colors.BOLD}{Icons.CHART} 响应分析报告{Colors.RESET}")
        print(f"{Colors.BOLD}{'─' * 40}{Colors.RESET}")

        # Performance
        perf_color = perf.get("color", Colors.WHITE)
        print(f"{Icons.ZAP} {Colors.BOLD}性能评级:{Colors.RESET} {perf_color}{perf.get('rating', 'N/A')}{Colors.RESET}")
        print(f"  响应时间: {perf.get('response_time_ms', 0)} ms")

        # Structure
        print(f"\n{Icons.FOLDER} {Colors.BOLD}数据结构:{Colors.RESET}")
        for key, value in struct.items():
            print(f"  {key}: {value}")

        # Security
        score = sec.get("score", 0)
        score_color = Colors.GREEN if score >= 80 else Colors.YELLOW if score >= 50 else Colors.RED
        print(f"\n{Icons.SHIELD} {Colors.BOLD}安全评分:{Colors.RESET} {score_color}{score:.0f}/100{Colors.RESET}")
        if sec.get("missing"):
            print(f"  {Colors.YELLOW}缺失安全头:{Colors.RESET}")
            for h in sec["missing"]:
                print(f"    - {h}")

        # Suggestions
        suggestions = analysis.get("suggestions", [])
        if suggestions:
            print(f"\n{Icons.MAGIC} {Colors.BOLD}优化建议:{Colors.RESET}")
            for s in suggestions:
                print(f"  {s}")

    @staticmethod
    def print_load_test(results: Dict[str, Any]):
        print(f"\n{Colors.BOLD}{Icons.FIRE} 压力测试结果{Colors.RESET}")
        print(f"{Colors.BOLD}{'─' * 50}{Colors.RESET}")
        print(f"  总请求数: {results.get('total_requests', 0)}")
        print(f"  成功: {Colors.GREEN}{results.get('successful', 0)}{Colors.RESET}")
        print(f"  失败: {Colors.RED}{results.get('failed', 0)}{Colors.RESET}")
        print(f"  总耗时: {results.get('total_time_sec', 0)}s")
        print(f"  RPS: {Colors.CYAN}{results.get('rps', 0)}{Colors.RESET}")

        lat = results.get("latency", {})
        print(f"\n{Icons.TIMER} 延迟分布:")
        print(f"  平均: {lat.get('avg_ms', 0)} ms")
        print(f"  P50: {lat.get('p50_ms', 0)} ms")
        print(f"  P95: {lat.get('p95_ms', 0)} ms")
        print(f"  P99: {lat.get('p99_ms', 0)} ms")
        print(f"  最小: {lat.get('min_ms', 0)} ms")
        print(f"  最大: {lat.get('max_ms', 0)} ms")

    @staticmethod
    def print_mock_data(data: Any):
        print(f"\n{Colors.BOLD}{Icons.MAGIC} 生成的Mock数据:{Colors.RESET}")
        print(OutputFormatter._format_json(data))

    @staticmethod
    def _format_json(data: Any) -> str:
        try:
            json_str = json.dumps(data, ensure_ascii=False, indent=2)
            # 简单语法高亮
            lines = json_str.split('\n')
            formatted = []
            for line in lines:
                if ':' in line and ('"' in line or "'" in line):
                    parts = line.split(':', 1)
                    key = parts[0]
                    value = parts[1] if len(parts) > 1 else ""
                    formatted.append(f"{Colors.CYAN}{key}{Colors.RESET}:{value}")
                else:
                    formatted.append(line)
            return '\n'.join(formatted)
        except:
            return str(data)

    @staticmethod
    def print_collection(name: str, requests: List[Dict]):
        print(f"\n{Colors.BOLD}{Icons.FOLDER} 请求集合: {name}{Colors.RESET}")
        print(f"{Colors.BOLD}{'─' * 50}{Colors.RESET}")
        for i, req in enumerate(requests, 1):
            method = req.get("method", "GET")
            method_color = Colors.GREEN if method == "GET" else Colors.YELLOW if method in ["POST", "PUT"] else Colors.RED
            print(f"  {i}. [{method_color}{method}{Colors.RESET}] {req.get('url', '')}")

# ═══════════════════════════════════════════════════════════════
# 📦 Collection Manager
# ═══════════════════════════════════════════════════════════════
class CollectionManager:
    """请求集合管理器"""

    COLLECTIONS_DIR = os.path.expanduser("~/.reqforge/collections")

    def __init__(self):
        os.makedirs(self.COLLECTIONS_DIR, exist_ok=True)

    def save(self, name: str, requests: List[Dict]):
        filepath = os.path.join(self.COLLECTIONS_DIR, f"{name}.json")
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump({"name": name, "requests": requests, "updated": datetime.now().isoformat()}, f, indent=2)
        return filepath

    def load(self, name: str) -> Optional[Dict]:
        filepath = os.path.join(self.COLLECTIONS_DIR, f"{name}.json")
        if os.path.exists(filepath):
            with open(filepath, 'r', encoding='utf-8') as f:
                return json.load(f)
        return None

    def list_collections(self) -> List[str]:
        files = os.listdir(self.COLLECTIONS_DIR)
        return [f.replace('.json', '') for f in files if f.endswith('.json')]

# ═══════════════════════════════════════════════════════════════
# 🎯 Main CLI
# ═══════════════════════════════════════════════════════════════
def create_parser() -> argparse.ArgumentParser:
    parser = argparse.ArgumentParser(
        description=f"{Icons.ROCKET} ReqForge-CLI - HTTP Request Intelligent Testing & Mock Engine",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog=f"""
{Colors.CYAN}示例:{Colors.RESET}
  reqforge GET https://api.github.com/users/octocat
  reqforge POST https://httpbin.org/post -d '{{"name":"test"}}'
  reqforge mock -s '{{"type":"object","properties":{{"id":{{"type":"integer"}}}}}}'
  reqforge load https://api.example.com/data -c 20 -n 200
  reqforge collection save my-api --from-history
        """
    )

    parser.add_argument("--version", action="version", version=f"%(prog)s {__version__}")

    subparsers = parser.add_subparsers(dest="command", help="可用命令")

    # GET/POST/PUT/DELETE/PATCH/HEAD/OPTIONS
    for method in RequestEngine.SUPPORTED_METHODS:
        cmd = subparsers.add_parser(method.lower(), help=f"发送HTTP {method}请求")
        cmd.add_argument("url", help="请求URL")
        cmd.add_argument("-d", "--data", help="请求体数据(JSON字符串或文件路径@file.json)")
        cmd.add_argument("-H", "--header", action="append", help="请求头 (格式: Key:Value)")
        cmd.add_argument("-p", "--param", action="append", help="URL参数 (格式: key=value)")
        cmd.add_argument("-a", "--analyze", action="store_true", help="分析响应")
        cmd.add_argument("-s", "--save", help="保存响应到文件")
        cmd.add_argument("--no-ssl", action="store_true", help="禁用SSL验证")
        cmd.add_argument("-t", "--timeout", type=int, default=30, help="超时时间(秒)")

    # Mock命令
    mock_cmd = subparsers.add_parser("mock", help="生成Mock数据")
    mock_cmd.add_argument("-s", "--schema", help="JSON Schema字符串")
    mock_cmd.add_argument("-f", "--file", help="Schema文件路径")
    mock_cmd.add_argument("-e", "--example", help="示例JSON文件路径")
    mock_cmd.add_argument("-c", "--count", type=int, default=1, help="生成数量")

    # Load测试命令
    load_cmd = subparsers.add_parser("load", help="压力测试")
    load_cmd.add_argument("url", help="目标URL")
    load_cmd.add_argument("-X", "--method", default="GET", help="HTTP方法")
    load_cmd.add_argument("-c", "--concurrent", type=int, default=10, help="并发数")
    load_cmd.add_argument("-n", "--requests", type=int, default=100, help="总请求数")
    load_cmd.add_argument("-d", "--data", help="请求体")
    load_cmd.add_argument("-H", "--header", action="append", help="请求头")

    # Collection命令
    coll_cmd = subparsers.add_parser("collection", help="请求集合管理")
    coll_sub = coll_cmd.add_subparsers(dest="coll_action")

    save_cmd = coll_sub.add_parser("save", help="保存请求集合")
    save_cmd.add_argument("name", help="集合名称")
    save_cmd.add_argument("--from-history", action="store_true", help="从历史记录创建")

    run_cmd = coll_sub.add_parser("run", help="运行请求集合")
    run_cmd.add_argument("name", help="集合名称")

    list_cmd = coll_sub.add_parser("list", help="列出所有集合")

    return parser


def parse_headers(header_list: Optional[List[str]]) -> Dict[str, str]:
    headers = {}
    if header_list:
        for h in header_list:
            if ':' in h:
                key, value = h.split(':', 1)
                headers[key.strip()] = value.strip()
    return headers


def parse_params(param_list: Optional[List[str]]) -> Dict[str, str]:
    params = {}
    if param_list:
        for p in param_list:
            if '=' in p:
                key, value = p.split('=', 1)
                params[key.strip()] = value.strip()
    return params


def parse_data(data_str: Optional[str]) -> Any:
    if not data_str:
        return None

    # 从文件读取
    if data_str.startswith('@'):
        filepath = data_str[1:]
        with open(filepath, 'r', encoding='utf-8') as f:
            return json.load(f)

    # 尝试解析JSON
    try:
        return json.loads(data_str)
    except json.JSONDecodeError:
        return data_str


def main():
    parser = create_parser()
    args = parser.parse_args()

    OutputFormatter.print_banner()

    if not args.command:
        parser.print_help()
        return

    engine = RequestEngine(timeout=getattr(args, 'timeout', 30),
                          verify_ssl=not getattr(args, 'no_ssl', False))

    # HTTP请求命令
    if args.command.upper() in RequestEngine.SUPPORTED_METHODS:
        headers = parse_headers(getattr(args, 'header', None))
        params = parse_params(getattr(args, 'param', None))
        data = parse_data(getattr(args, 'data', None))

        print(f"{Icons.ROCKET} 发送 {args.command.upper()} 请求到 {args.url}...")

        response = engine.request(args.command.upper(), args.url,
                                  headers=headers, params=params, data=data)

        OutputFormatter.print_response(response)

        if getattr(args, 'analyze', False):
            analysis = ResponseAnalyzer.analyze(response)
            OutputFormatter.print_analysis(analysis)

        if getattr(args, 'save', None):
            with open(args.save, 'w', encoding='utf-8') as f:
                json.dump(response, f, ensure_ascii=False, indent=2)
            print(f"{Icons.CHECK} 响应已保存到 {args.save}")

    # Mock命令
    elif args.command == "mock":
        schema = None
        if getattr(args, 'schema', None):
            schema = json.loads(args.schema)
        elif getattr(args, 'file', None):
            with open(args.file, 'r', encoding='utf-8') as f:
                schema = json.load(f)
        elif getattr(args, 'example', None):
            with open(args.example, 'r', encoding='utf-8') as f:
                example = json.load(f)
                schema = MockGenerator._infer_schema(example)

        if schema:
            count = getattr(args, 'count', 1)
            for i in range(count):
                if count > 1:
                    print(f"\n{Colors.BOLD}--- Mock数据 #{i+1} ---{Colors.RESET}")
                data = MockGenerator.generate(schema)
                OutputFormatter.print_mock_data(data)
        else:
            # 默认生成用户对象
            default_schema = {
                "type": "object",
                "properties": {
                    "id": {"type": "integer", "minimum": 1, "maximum": 9999},
                    "name": {"type": "string"},
                    "email": {"type": "string", "format": "email"},
                    "avatar": {"type": "string", "format": "uri"},
                    "created_at": {"type": "string", "format": "date-time"},
                    "is_active": {"type": "boolean"}
                }
            }
            data = MockGenerator.generate(default_schema)
            OutputFormatter.print_mock_data(data)

    # 压力测试命令
    elif args.command == "load":
        tester = LoadTester(engine)
        headers = parse_headers(getattr(args, 'header', None))
        data = parse_data(getattr(args, 'data', None))

        print(f"{Icons.FIRE} 开始压力测试...")
        print(f"  URL: {args.url}")
        print(f"  方法: {args.method}")
        print(f"  并发: {args.concurrent}")
        print(f"  请求数: {args.requests}")

        results = tester.run(args.method, args.url,
                            concurrent=args.concurrent,
                            requests=args.requests,
                            headers=headers, data=data)

        OutputFormatter.print_load_test(results)

    # Collection命令
    elif args.command == "collection":
        manager = CollectionManager()

        if args.coll_action == "list":
            collections = manager.list_collections()
            if collections:
                print(f"{Icons.FOLDER} 已保存的集合:")
                for c in collections:
                    print(f"  - {c}")
            else:
                print(f"{Icons.INFO} 暂无保存的集合")

        elif args.coll_action == "save":
            # 示例集合
            sample_requests = [
                {"method": "GET", "url": "https://api.github.com/users/octocat", "headers": {}},
                {"method": "POST", "url": "https://httpbin.org/post", "data": {"test": True}}
            ]
            filepath = manager.save(args.name, sample_requests)
            print(f"{Icons.CHECK} 集合 '{args.name}' 已保存到 {filepath}")

        elif args.coll_action == "run":
            coll = manager.load(args.name)
            if coll:
                OutputFormatter.print_collection(args.name, coll.get("requests", []))
                for req in coll.get("requests", []):
                    print(f"\n{Icons.ROCKET} 执行: {req.get('method')} {req.get('url')}")
                    resp = engine.request(req.get("method", "GET"), req.get("url"),
                                         headers=req.get("headers", {}),
                                         data=req.get("data"))
                    OutputFormatter.print_response(resp)
            else:
                print(f"{Icons.CROSS} 集合 '{args.name}' 不存在")


if __name__ == "__main__":
    main()
