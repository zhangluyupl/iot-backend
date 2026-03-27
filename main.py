"""
IoT 设备监控平台 - FastAPI 后端
模拟 G7 易流风格的设备数据接口
"""
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from datetime import datetime
import random

app = FastAPI(title="IoT设备监控API", version="1.0.0")

# CORS：允许 React 前端跨域访问
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# ============ 数据模型 ============
class Device(BaseModel):
    id: str
    name: str
    type: str          # "truck" | "sensor" | "camera"
    status: str        # "online" | "offline" | "warning"
    location: str
    lat: float
    lng: float
    speed: float       # km/h
    temp: float         # 温度 °C
    last_update: str

class Alert(BaseModel):
    id: str
    device_id: str
    device_name: str
    level: str         # "info" | "warning" | "critical"
    message: str
    time: str

class TrajectoryPoint(BaseModel):
    lat: float
    lng: float
    timestamp: str
    speed: float

# ============ Mock 数据生成 ============
TRUCK_NAMES = ["京A·12345", "沪B·67890", "粤C·11111", "浙D·22222", "冀E·33333"]
LOCATIONS = ["京沪高速", "G7高速", "G15沈海", "G45大广", "G4京港澳"]
STATUSES = ["online", "online", "online", "offline", "warning"]  # online 概率更高

devices_db: list[Device] = []
alerts_db: list[Alert] = []

def generate_devices():
    global devices_db
    devices_db = []
    for i, name in enumerate(TRUCK_NAMES):
        status = random.choice(STATUSES)
        devices_db.append(Device(
            id=f"DEV-{i+1:03d}",
            name=name,
            type="truck",
            status=status,
            location=random.choice(LOCATIONS),
            lat=31.0 + random.uniform(-5, 5),
            lng=121.0 + random.uniform(-10, 8),
            speed=random.uniform(0, 120) if status == "online" else 0,
            temp=random.uniform(15, 35) if status != "offline" else 0,
            last_update=datetime.now().strftime("%H:%M:%S")
        ))

def generate_alerts():
    global alerts_db
    alerts_db = []
    levels = ["info", "warning", "critical"]
    messages = [
        ("温度异常升高", "warning"),
        ("偏离预定路线", "info"),
        ("急刹车事件", "critical"),
        ("设备离线", "warning"),
        ("超速告警", "warning"),
        ("驾驶超时", "info"),
        ("电池电量低", "info"),
    ]
    for i in range(random.randint(3, 8)):
        msg, level = random.choice(messages)
        dev = random.choice(devices_db)
        alerts_db.append(Alert(
            id=f"ALT-{i+1:03d}",
            device_id=dev.id,
            device_name=dev.name,
            level=level,
            message=msg,
            time=datetime.now().strftime("%H:%M:%S")
        ))

generate_devices()
generate_alerts()

# ============ 路由 ============
@app.get("/")
def root():
    return {"message": "IoT设备监控API - G7易流风格", "version": "1.0.0"}

# 设备列表
@app.get("/api/devices")
def get_devices():
    """获取所有设备状态列表"""
    return {
        "total": len(devices_db),
        "devices": devices_db,
        "summary": {
            "online": sum(1 for d in devices_db if d.status == "online"),
            "offline": sum(1 for d in devices_db if d.status == "offline"),
            "warning": sum(1 for d in devices_db if d.status == "warning"),
        }
    }

# 单个设备详情
@app.get("/api/devices/{device_id}")
def get_device(device_id: str):
    for d in devices_db:
        if d.id == device_id:
            return d
    return {"error": "设备不存在"}

# AI 异常告警
@app.get("/api/alerts")
def get_alerts():
    """AI 分析得出的异常告警列表"""
    return {
        "total": len(alerts_db),
        "alerts": alerts_db
    }

# 设备轨迹
@app.get("/api/devices/{device_id}/trajectory")
def get_trajectory(device_id: str, points: int = 20):
    """获取设备历史轨迹（模拟数据）"""
    for d in devices_db:
        if d.id == device_id:
            base_lat, base_lng = d.lat, d.lng
            trajectory = []
            for i in range(points):
                trajectory.append({
                    "lat": base_lat + random.uniform(-0.5, 0.5),
                    "lng": base_lng + random.uniform(-0.8, 0.8),
                    "timestamp": f"{datetime.now().hour - i:02d}:{(i * 3) % 60:02d}:00",
                    "speed": random.uniform(60, 100)
                })
            return {"device_id": device_id, "trajectory": trajectory}
    return {"error": "设备不存在"}

# 数据统计看板
@app.get("/api/stats")
def get_stats():
    """数据统计（ECharts 图表用）"""
    return {
        "today": {
            "total_runs": random.randint(120, 200),
            "total_distance": random.randint(8000, 15000),
            "avg_speed": round(random.uniform(65, 85), 1),
            "alert_count": len(alerts_db),
        },
        "weekly": {
            "labels": ["周一", "周二", "周三", "周四", "周五", "周六", "周日"],
            "runs": [random.randint(100, 200) for _ in range(7)],
            "alerts": [random.randint(3, 12) for _ in range(7)],
        },
        "device_status": {
            "online": sum(1 for d in devices_db if d.status == "online"),
            "offline": sum(1 for d in devices_db if d.status == "offline"),
            "warning": sum(1 for d in devices_db if d.status == "warning"),
        }
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
