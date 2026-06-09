# ReqForge-CLI Makefile
# 轻量级终端HTTP请求智能测试与Mock引擎

.PHONY: help install test lint clean build run-example

help:
	@echo "🚀 ReqForge-CLI - Available Commands:"
	@echo ""
	@echo "  make install      - 安装到本地环境"
	@echo "  make test         - 运行测试套件"
	@echo "  make lint         - 代码风格检查"
	@echo "  make clean        - 清理构建产物"
	@echo "  make build        - 构建分发包"
	@echo "  make run-example  - 运行示例请求"
	@echo ""

install:
	@echo "📦 安装 ReqForge-CLI..."
	pip install -e .
	@echo "✅ 安装完成! 使用: reqforge --help"

test:
	@echo "🧪 运行测试套件..."
	python -m unittest tests.test_reqforge -v

lint:
	@echo "🔍 代码风格检查..."
	python -m py_compile reqforge.py
	@echo "✅ 语法检查通过"

clean:
	@echo "🧹 清理构建产物..."
	rm -rf build/ dist/ *.egg-info __pycache__ .pytest_cache
	find . -name "*.pyc" -delete
	find . -name "__pycache__" -type d -delete
	@echo "✅ 清理完成"

build: clean
	@echo "🔨 构建分发包..."
	python setup.py sdist bdist_wheel
	@echo "✅ 构建完成"

run-example:
	@echo "🚀 运行示例请求..."
	python reqforge.py GET https://httpbin.org/get -a
