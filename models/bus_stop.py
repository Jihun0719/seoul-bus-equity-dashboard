"""개별 버스정류소를 표현하는 데이터 모델.

README 필수 인터페이스: stop_id, latitude, longitude, district,
get_location(), get_district().
"""

from dataclasses import dataclass


@dataclass(frozen=True)
class BusStop:
    """정류소 한 곳의 전처리된 기본 정보를 보관하는 읽기 전용 객체."""

    stop_id: str
    latitude: float
    longitude: float
    district: str
    stop_name: str = ""
    district_code: str = ""

    def get_location(self) -> tuple[float, float]:
        """(위도, 경도) 순서의 튜플을 반환합니다."""
        return (self.latitude, self.longitude)

    def get_district(self) -> str:
        """소속 자치구 이름을 반환합니다."""
        return self.district
