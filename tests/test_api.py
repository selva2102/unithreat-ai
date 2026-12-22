import pytest
import httpx
from backend.main import app

@pytest.mark.asyncio
async def test_api_endpoints():
    transport = httpx.ASGITransport(app=app)
    async with httpx.AsyncClient(transport=transport, base_url="http://test") as client:
        # Health
        res = await client.get("/api/health")
        assert res.status_code == 200
        data = res.json()
        assert data["mode"] == "STRICT_READ_ONLY_OBSERVATION"
        assert data["payload_decryption"] == "DISABLED"

        # Metrics
        res = await client.get("/api/metrics")
        assert res.status_code == 200
        assert res.json()["read_only_mode"] is True

        # Models
        res = await client.get("/api/models")
        assert res.status_code == 200
        assert "accuracy" in res.json()

        # Traffic
        res = await client.get("/api/traffic")
        assert res.status_code == 200

        # Benchmark
        res = await client.post("/api/benchmark/run", json={"target_flows_per_sec": 500, "duration_sec": 1.0})
        assert res.status_code == 200
        assert "observed_flows_per_sec" in res.json()
