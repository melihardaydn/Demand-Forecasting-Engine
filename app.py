def forecast(history, window=3):
    if window < 1 or len(history) < window:
        raise ValueError("Insufficient history")
    return sum(history[-window:]) / window

def backtest(values, window=3):
    if len(values) <= window:
        raise ValueError("Insufficient evaluation data")
    errors = [abs(values[i]-forecast(values[:i], window)) for i in range(window,len(values))]
    return sum(errors)/len(errors)

if __name__ == '__main__':
    data = [12, 15, 14, 18, 20, 19, 22]
    print({'forecast': forecast(data), 'MAE': backtest(data)})
