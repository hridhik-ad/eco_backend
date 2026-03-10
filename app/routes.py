from fastapi import APIRouter, Depends, HTTPException
from typing import List

from app.db import User, SensorReading, Alert
from app.users import current_active_user
from app.schemas import TrendsResponse, AnalysisResponse

router = APIRouter(prefix="/api/v1", tags=["Data"])


@router.get("/dashboard", response_model=SensorReading)
async def get_dashboard_stats(user: User = Depends(current_active_user)):
    latest_reading = await SensorReading.find(
        SensorReading.user_id == user.id
    ).sort(-SensorReading.timestamp).first_or_none()

    if not latest_reading:
        raise HTTPException(status_code=404, detail="No sensor data found")
    return latest_reading


@router.get("/analysis", response_model=AnalysisResponse)
async def get_soil_analysis(user: User = Depends(current_active_user)):
    latest = await SensorReading.find(
        SensorReading.user_id == user.id
    ).sort(-SensorReading.timestamp).first_or_none()

    if not latest:
        raise HTTPException(status_code=404, detail="Data required for analysis")

    # Calculate health score based on pH range
    score = 85 if 5.5 <= latest.ph_level <= 7.0 else 60

    return AnalysisResponse(
        healthScore=score,
        isOrganic=True,
        metrics={"ph": "Optimal", "ec": "Warning"},
    )


@router.get("/trends", response_model=TrendsResponse)
async def get_trends(range: str, user: User = Depends(current_active_user)):
    readings = await SensorReading.find(
        SensorReading.user_id == user.id
    ).sort(+SensorReading.timestamp).to_list()

    return TrendsResponse(
        nitrogen=[r.ph_level for r in readings],
        ec=[r.ec_value for r in readings],
    )


@router.get("/alerts", response_model=List[Alert])
async def get_alerts(user: User = Depends(current_active_user)):
    alerts = await Alert.find(
        Alert.user_id == user.id,
        Alert.is_active == True,
    ).sort(-Alert.timestamp).to_list()

    return alerts
