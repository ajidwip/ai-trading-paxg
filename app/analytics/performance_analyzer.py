from app.utils.logger import get_logger


class PerformanceAnalyzer:

    def __init__(self, trade_history):

        self.logger = get_logger(self.__class__.__name__)
        self.trade_history = trade_history

    # ==========================
    # MAIN REPORT
    # ==========================

    def test(self):
        return self.generate_report()

    def generate_report(self):

        trades = self.trade_history.history

        if len(trades) == 0:
            return {
                "message": "NO TRADES YET"
            }

        total_trades = len(trades)

        wins = [t for t in trades if t["pnl"] > 0]
        losses = [t for t in trades if t["pnl"] <= 0]

        win_rate = (len(wins) / total_trades) * 100

        total_pnl = sum(t["pnl"] for t in trades)

        avg_win = (
            sum(t["pnl"] for t in wins) / len(wins)
            if len(wins) > 0 else 0
        )

        avg_loss = (
            sum(t["pnl"] for t in losses) / len(losses)
            if len(losses) > 0 else 0
        )

        profit_factor = (
            sum(t["pnl"] for t in wins) /
            abs(sum(t["pnl"] for t in losses))
            if len(losses) > 0 and sum(t["pnl"] for t in losses) != 0
            else 0
        )

        best_trade = max(trades, key=lambda x: x["pnl"])
        worst_trade = min(trades, key=lambda x: x["pnl"])

        report = {

            "total_trades": total_trades,
            "win_rate": round(win_rate, 2),
            "total_pnl": round(total_pnl, 2),
            "avg_win": round(avg_win, 2),
            "avg_loss": round(avg_loss, 2),
            "profit_factor": round(profit_factor, 2),
            "best_trade": best_trade,
            "worst_trade": worst_trade
        }

        self.logger.info("===== PERFORMANCE REPORT =====")
        self.logger.info(f"TOTAL TRADES : {total_trades}")
        self.logger.info(f"WIN RATE     : {win_rate:.2f}%")
        self.logger.info(f"TOTAL PNL    : {total_pnl:.2f}")
        self.logger.info(f"AVG WIN      : {avg_win:.2f}")
        self.logger.info(f"AVG LOSS     : {avg_loss:.2f}")
        self.logger.info(f"PROFIT FACTOR: {profit_factor:.2f}")
        self.logger.info(f"BEST TRADE   : {best_trade}")
        self.logger.info(f"WORST TRADE  : {worst_trade}")
        self.logger.info("==============================")

        return report