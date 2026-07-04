class Statistics:

    def __init__(self):

        self.total_trade = 0
        self.win = 0
        self.loss = 0

        self.total_profit = 0

    def add(self, pnl):

        self.total_trade += 1

        self.total_profit += pnl

        if pnl > 0:
            self.win += 1
        else:
            self.loss += 1

    def summary(self):

        if self.total_trade == 0:

            return

        winrate = (
            self.win /
            self.total_trade
        ) * 100

        print()

        print("========================")

        print(f"Trade : {self.total_trade}")

        print(f"Win   : {self.win}")

        print(f"Lose  : {self.loss}")

        print(f"Win%  : {winrate:.2f}")

        print(f"PnL   : {self.total_profit:.2f}")

        print("========================")