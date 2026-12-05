import pytest
from solana.rpc.async_api import AsyncClient
from solders.keypair import Keypair
from solders.pubkey import Pubkey

LOCAL_VALIDATOR = "http://127.0.0.1:8899"


@pytest.mark.asyncio
async def test_local_validator_is_reachable():
    """Интеграционный тест: нужен запущенный `solana-test-validator`."""
    client = AsyncClient(LOCAL_VALIDATOR)
    try:
        connected = await client.is_connected()
    except Exception:
        connected = False
    finally:
        await client.close()
    if not connected:
        pytest.skip("локальный валидатор Solana не запущен")


def test_key_generation():
    kp = Keypair()
    assert isinstance(kp.pubkey(), Pubkey)
