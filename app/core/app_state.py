class AppState:

    def __init__(self):

        self.current_price = 0.0

        self.last_signal = "HOLD"

        self.last_probability = 0.0

        self.position = None

        self.entry = 0.0

        self.sl = 0.0

        self.tp = 0.0

        self.total_trade = 0

        self.win_rate = 0.0

        self.total_pnl = 0.0


app_state = AppState()