from bot.client import get_client
from bot.logging_config import logger

client = get_client()

def place_market(symbol, side, qty):

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="MARKET",
        quantity=qty
    )

    logger.info(response)
    return response


def place_limit(symbol, side, qty, price):

    response = client.futures_create_order(
        symbol=symbol,
        side=side,
        type="LIMIT",
        quantity=qty,
        price=price,
        timeInForce="GTC"
    )

    logger.info(response)
    return response