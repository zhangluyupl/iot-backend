# IoT 设备监控平台 - 后端

## 技术栈
- Python 3.11
- FastAPI
- uvicorn（ASGI 服务器）
- Pydantic（数据验证）

## 快速启动

```bash
# 激活虚拟环境
source venv/bin/activate

# 启动服务器
python main.py
# 或
uvicorn main:app --reload --port 8000
```

## API 接口

| 接口 | 方法 | 说明 |
|------|------|------|
| `http://localhost:8000/` | GET | 根路由 |
| `http://localhost:8000/api/devices` | GET | 设备列表 + 状态统计 |
| `http://localhost:8000/api/devices/{id}` | GET | 单个设备详情 |
| `http://localhost:8000/api/devices/{id}/trajectory` | GET | 设备轨迹（模拟数据） |
| `http://localhost:8000/api/alerts` | GET | AI 异常告警列表 |
| `http://localhost:8000/api/stats` | GET | 看板统计数据 |

## 测试

```bash
# 启动后浏览器打开
open http://localhost:8000/docs
# FastAPI 自动生成的 API 文档
```
