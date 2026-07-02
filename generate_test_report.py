#!/usr/bin/env python3
# -*- coding: utf-8 -*-
"""
M5 测试报告生成脚本 - 售前演示助手 Skill

此脚本自动执行所有测试用例并生成完整的测试报告。
使用方法:
    python generate_test_report.py
"""

import os
import sys
import subprocess
import json
from datetime import datetime
from pathlib import Path


class TestReportGenerator:
    """测试报告生成器"""
    
    def __init__(self):
        self.base_dir = Path(__file__).parent
        self.test_results = {
            "unit": [],
            "integration": [],
            "e2e": []
        }
        self.summary = {
            "total": 0,
            "passed": 0,
            "failed": 0,
            "skipped": 0
        }
    
    def run_tests(self, test_path, test_type):
        """运行指定路径的测试"""
        print(f"\n{'='*60}")
        print(f"运行 {test_type} 测试: {test_path}")
        print('='*60)
        
        cmd = [
            sys.executable, "-m", "pytest",
            str(test_path),
            "-v",
            "--tb=short",
            "--json-report",
            f"--json-report-file={self.base_dir / 'test_results' / f'{test_type}_results.json'}"
        ]
        
        try:
            result = subprocess.run(
                cmd,
                cwd=self.base_dir,
                capture_output=True,
                text=True,
                timeout=300  # 5分钟超时
            )
            
            # 解析结果
            if result.returncode == 0:
                status = "PASSED"
            else:
                status = "FAILED"
            
            return {
                "type": test_type,
                "path": str(test_path),
                "status": status,
                "stdout": result.stdout,
                "stderr": result.stderr,
                "returncode": result.returncode
            }
            
        except subprocess.TimeoutExpired:
            return {
                "type": test_type,
                "path": str(test_path),
                "status": "TIMEOUT",
                "stdout": "",
                "stderr": "Test execution timed out after 5 minutes",
                "returncode": -1
            }
        except Exception as e:
            return {
                "type": test_type,
                "path": str(test_path),
                "status": "ERROR",
                "stdout": "",
                "stderr": str(e),
                "returncode": -1
            }
    
    def parse_test_results(self, test_type):
        """解析测试结果 JSON 文件"""
        json_file = self.base_dir / 'test_results' / f'{test_type}_results.json'
        
        if not json_file.exists():
            return None
        
        with open(json_file, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        return {
            "total": data.get("summary", {}).get("total", 0),
            "passed": data.get("summary", {}).get("passed", 0),
            "failed": data.get("summary", {}).get("failed", 0),
            "skipped": data.get("summary", {}).get("skipped", 0),
            "duration": data.get("summary", {}).get("duration", 0),
            "tests": data.get("tests", [])
        }
    
    def generate_summary(self):
        """生成测试摘要"""
        summary_lines = [
            "="*60,
            "M5 测试报告 - 售前演示助手 Skill",
            "="*60,
            f"测试日期: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}",
            f"测试环境: Python {sys.version.split()[0]}",
            "",
            "测试结果汇总:",
            "-"*60
        ]
        
        for test_type in ["unit", "integration", "e2e"]:
            results = self.parse_test_results(test_type)
            if results:
                summary_lines.append(f"\n{test_type.upper()} 测试:")
                summary_lines.append(f"  总计: {results['total']}")
                summary_lines.append(f"  通过: {results['passed']}")
                summary_lines.append(f"  失败: {results['failed']}")
                summary_lines.append(f"  跳过: {results['skipped']}")
                summary_lines.append(f"  耗时: {results['duration']:.2f}s")
                
                self.summary["total"] += results["total"]
                self.summary["passed"] += results["passed"]
                self.summary["failed"] += results["failed"]
                self.summary["skipped"] += results["skipped"]
        
        summary_lines.extend([
            "",
            "-"*60,
            f"总测试数: {self.summary['total']}",
            f"通过: {self.summary['passed']}",
            f"失败: {self.summary['failed']}",
            f"跳过: {self.summary['skipped']}",
            f"通过率: {self.summary['passed']/self.summary['total']*100:.1f}%" if self.summary['total'] > 0 else "N/A",
            "="*60
        ])
        
        return "\n".join(summary_lines)
    
    def generate_html_report(self):
        """生成 HTML 格式的测试报告"""
        html_template = """
<!DOCTYPE html>
<html lang="zh-CN">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>M5 测试报告 - 售前演示助手 Skill</title>
    <style>
        body {{ font-family: Arial, sans-serif; margin: 40px; }}
        h1 {{ color: #2c3e50; border-bottom: 2px solid #3498db; padding-bottom: 10px; }}
        h2 {{ color: #34495e; margin-top: 30px; }}
        .summary {{ background: #ecf0f1; padding: 20px; border-radius: 5px; }}
        .passed {{ color: #27ae60; font-weight: bold; }}
        .failed {{ color: #e74c3c; font-weight: bold; }}
        .skipped {{ color: #f39c12; font-weight: bold; }}
        table {{ width: 100%; border-collapse: collapse; margin-top: 20px; }}
        th, td {{ border: 1px solid #ddd; padding: 12px; text-align: left; }}
        th {{ background-color: #3498db; color: white; }}
        tr:nth-child(even) {{ background-color: #f2f2f2; }}
        .timestamp {{ color: #7f8c8d; font-size: 0.9em; }}
    </style>
</head>
<body>
    <h1>M5 测试报告 - 售前演示助手 Skill</h1>
    
    <p class="timestamp">测试日期: {timestamp}</p>
    
    <div class="summary">
        <h2>测试结果汇总</h2>
        <table>
            <tr>
                <th>测试类型</th>
                <th>总计</th>
                <th>通过</th>
                <th>失败</th>
                <th>跳过</th>
                <th>耗时</th>
            </tr>
            {test_rows}
        </table>
        
        <h3>总体统计</h3>
        <ul>
            <li>总测试数: <strong>{total}</strong></li>
            <li>通过: <span class="passed">{passed}</span></li>
            <li>失败: <span class="failed">{failed}</span></li>
            <li>跳过: <span class="skipped">{skipped}</span></li>
            <li>通过率: <strong>{pass_rate}%</strong></li>
        </ul>
    </div>
    
    <h2>详细测试结果</h2>
    {detailed_results}
    
    <footer>
        <p class="timestamp">报告生成时间: {timestamp}</p>
    </footer>
</body>
</html>
"""
        
        # 生成测试行
        test_rows = ""
        detailed_results = ""
        
        for test_type in ["unit", "integration", "e2e"]:
            results = self.parse_test_results(test_type)
            if results:
                test_rows += f"""
            <tr>
                <td>{test_type.upper()}</td>
                <td>{results['total']}</td>
                <td class="passed">{results['passed']}</td>
                <td class="failed">{results['failed']}</td>
                <td class="skipped">{results['skipped']}</td>
                <td>{results['duration']:.2f}s</td>
            </tr>
"""
                
                # 添加详细结果
                detailed_results += f"<h3>{test_type.upper()} 测试详情</h3>"
                detailed_results += "<table><tr><th>测试名称</th><th>状态</th><th>耗时</th></tr>"
                
                for test in results.get("tests", []):
                    status_class = "passed" if test["outcome"] == "passed" else "failed"
                    detailed_results += f"""
                <tr>
                    <td>{test['nodeid']}</td>
                    <td class="{status_class}">{test['outcome']}</td>
                    <td>{test.get('duration', 0):.3f}s</td>
                </tr>
"""
                
                detailed_results += "</table>"
        
        # 填充模板
        timestamp = datetime.now().strftime('%Y-%m-%d %H:%M:%S')
        pass_rate = (self.summary['passed']/self.summary['total']*100) if self.summary['total'] > 0 else 0
        
        html_content = html_template.format(
            timestamp=timestamp,
            test_rows=test_rows,
            detailed_results=detailed_results,
            total=self.summary['total'],
            passed=self.summary['passed'],
            failed=self.summary['failed'],
            skipped=self.summary['skipped'],
            pass_rate=f"{pass_rate:.1f}"
        )
        
        return html_content
    
    def save_reports(self):
        """保存所有报告文件"""
        # 创建输出目录
        output_dir = self.base_dir / 'test_results'
        output_dir.mkdir(exist_ok=True)
        
        # 保存文本摘要
        summary = self.generate_summary()
        summary_file = output_dir / 'test_summary.txt'
        with open(summary_file, 'w', encoding='utf-8') as f:
            f.write(summary)
        print(f"\n✅ 文本摘要已保存: {summary_file}")
        
        # 保存 HTML 报告
        html_report = self.generate_html_report()
        html_file = output_dir / 'test_report.html'
        with open(html_file, 'w', encoding='utf-8') as f:
            f.write(html_report)
        print(f"✅ HTML 报告已保存: {html_file}")
        
        # 保存 JSON 原始数据
        json_data = {
            "timestamp": datetime.now().isoformat(),
            "summary": self.summary,
            "details": {
                test_type: self.parse_test_results(test_type)
                for test_type in ["unit", "integration", "e2e"]
            }
        }
        json_file = output_dir / 'test_report.json'
        with open(json_file, 'w', encoding='utf-8') as f:
            json.dump(json_data, f, indent=2, ensure_ascii=False)
        print(f"✅ JSON 数据已保存: {json_file}")
    
    def run_all_tests(self):
        """运行所有测试并生成报告"""
        print("\n🚀 开始执行 M5 测试套件...")
        
        # 定义测试路径
        test_paths = {
            "unit": [
                self.base_dir / "tests" / "unit" / "agents" / "tools" / "test_format_memo.py",
                self.base_dir / "tests" / "unit" / "agents" / "mcp" / "test_mcp_client.py",
                self.base_dir / "tests" / "unit" / "agents" / "memory" / "test_presales_namespace.py"
            ],
            "integration": [
                self.base_dir / "tests" / "integration" / "test_skills_presales.py",
                self.base_dir / "tests" / "integration" / "test_channel_dingtalk_trigger.py",
                self.base_dir / "tests" / "integration" / "test_mcp_call_sequence.py"
            ],
            "e2e": [
                self.base_dir / "tests" / "e2e" / "test_presales_e2e.py",
                self.base_dir / "tests" / "e2e" / "test_fallback_modes.py"
            ]
        }
        
        # 运行单元测试
        for test_path in test_paths["unit"]:
            if test_path.exists():
                result = self.run_tests(test_path, "unit")
                self.test_results["unit"].append(result)
            else:
                print(f"⚠️  测试文件不存在: {test_path}")
        
        # 运行集成测试
        for test_path in test_paths["integration"]:
            if test_path.exists():
                result = self.run_tests(test_path, "integration")
                self.test_results["integration"].append(result)
            else:
                print(f"⚠️  测试文件不存在: {test_path}")
        
        # 运行 E2E 测试
        for test_path in test_paths["e2e"]:
            if test_path.exists():
                result = self.run_tests(test_path, "e2e")
                self.test_results["e2e"].append(result)
            else:
                print(f"⚠️  测试文件不存在: {test_path}")
        
        # 生成并保存报告
        print("\n 生成测试报告...")
        self.save_reports()
        
        # 打印最终摘要
        print("\n" + self.generate_summary())
        
        # 返回退出码
        if self.summary['failed'] > 0:
            return 1
        return 0


def main():
    """主函数"""
    generator = TestReportGenerator()
    exit_code = generator.run_all_tests()
    sys.exit(exit_code)


if __name__ == "__main__":
    main()
