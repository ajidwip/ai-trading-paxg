from app.trading.binance_futures_service import BinanceFuturesService

service = BinanceFuturesService()

print(service.ping())

print(service.set_cross_margin())

print(service.set_leverage())

print(service.get_balance())

print(service.get_price())

print(service.get_position())