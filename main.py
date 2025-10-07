class Stock:
    """
    Represents a stock with its current market price.
    
    Attributes:
        symbol (str): Stock ticker symbol (e.g., "META", "AAPL")
        price (float): Current price per share
    """
    
    def __init__(self, symbol, price):
        self.symbol = symbol
        self.price = price
    
    def current_price(self, latest_price=None):
        """
        Get or update the current stock price.
        
        Args:
            latest_price (float, optional): New price to update
            
        Returns:
            float: Current price per share
        """
        if latest_price is not None:
            self.price = latest_price
        return self.price


class Portfolio:
    """
    Manages a collection of stocks with target allocations.
    
    The portfolio tracks:
    - Which stocks you own and how many shares
    - What percentage of your portfolio each stock should represent
    
    Attributes:
        holdings (dict): Maps symbol -> (Stock, shares_owned)
        allocations (dict): Maps symbol -> target_percentage (0-100)
    """
    
    def __init__(self):
        self.holdings = {}      # {symbol: (Stock, shares)}
        self.allocations = {}   # {symbol: percentage}
    
    def add_stock(self, stock, shares):
        """
        Add a stock to the portfolio with the number of shares owned.
        
        Args:
            stock (Stock): The stock to add
            shares (float): Number of shares owned
        """
        if shares < 0:
            raise ValueError("Shares must be non-negative")
        self.holdings[stock.symbol] = (stock, shares)
    
    def set_allocations(self, allocations):
        """
        Set target allocation percentages for the portfolio.
        
        Args:
            allocations (dict): Maps symbol -> percentage (must sum to 100)
        """
        total = sum(allocations.values())
        if abs(total - 100.0) > 1e-6:
            raise ValueError(f"Allocations must sum to 100 (got {total})")
        self.allocations = allocations
    
    def total_value(self):
        """Calculate total portfolio value based on current prices."""
        return sum(
            stock.current_price() * shares 
            for stock, shares in self.holdings.values()
        )
    
    def rebalance(self):
        """
        Calculate which stocks to buy or sell to match target allocations.
        Returns:
            dict: Maps symbol -> action description
        """
        total = self.total_value()
        
        if total == 0:
            return {"Error": "Portfolio value is zero, cannot rebalance"}
        
        actions = {}
        
        # Calculate desired value for each allocation
        desired_values = {
            symbol: total * (percentage / 100.0)
            for symbol, percentage in self.allocations.items()
        }
        
        # Compare current vs desired for each holding
        for symbol, (stock, shares) in self.holdings.items():
            current_value = stock.current_price() * shares
            desired_value = desired_values.get(symbol, 0)
            
            value_diff = desired_value - current_value
            
            # Skip if difference is negligible (< 1 cent)
            if abs(value_diff) < 0.01:
                continue
            
            # Convert value difference to shares
            share_diff = value_diff / stock.current_price()
            
            if value_diff > 0:
                actions[symbol] = (
                    f"Buy {share_diff:.2f} shares of {symbol} "
                    f"(${value_diff:.2f})"
                )
            else:
                actions[symbol] = (
                    f"Sell {abs(share_diff):.2f} shares of {symbol} "
                    f"(${abs(value_diff):.2f})"
                )
        
        return actions if actions else {"Status": "Portfolio is balanced"}



if __name__ == "__main__":
    
    meta = Stock("META", 707)
    aapl = Stock("AAPL", 251)
    
   
    portfolio = Portfolio()
    portfolio.add_stock(meta, shares=10)  
    portfolio.add_stock(aapl, shares=5)  
    
    
    portfolio.set_allocations({"META": 40, "AAPL": 60})
    
    
    print(f"Total portfolio value: ${portfolio.total_value():.2f}")
    print("\nRebalance actions:")
    for symbol, action in portfolio.rebalance().items():
        print(f"  - {action}")