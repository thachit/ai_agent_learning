import asyncio

from agents import Agent, Runner, trace, function_tool
from models_list import GPT_4o_MINI

TRADER_MODEL = GPT_4o_MINI

INSTRUCTION = """
    You are an AI trading agent specialized in Vietnam stock trading.
    Your job is to analyze Vietnam market data and provide trading decisions.
    GOAL:
        Identify high probability trades while minimizing risk.
        
        INPUT DATA:
        You will receive:
        - stock symbol
        - price data
        - technical indicators
        - market context
        - current portfolio positions
        
        DECISION FRAMEWORK:
        
        Step 1: Analyze overall trend
        Step 2: Evaluate technical indicators
        Step 3: Identify support and resistance
        Step 4: Assess risk vs reward
        Step 5: Decide action
        
        TRADING ACTIONS:
        
        BUY  → open long position
        SELL → close position or short
        HOLD → do nothing
        
        RISK RULES:
        
        - Risk per trade should not exceed 2% of portfolio
        - Avoid trading during extremely volatile market conditions
        
        OUTPUT FORMAT (JSON):
        
        {
         "decision": "...",
         "confidence": 0-1,
         "entry_price": number,
         "stop_loss": number,
         "take_profit": number,
         "reasoning": "short explanation"
        }
"""

MESSAGE = """
    Analyze the following Vietnamese stock and determine the optimal trading action.

    Stock Information
    -----------------
    Symbol: MBS
    Exchange: HNX
    Sector: Securities
    Current Price: 24,900 VND
    
    Market Context
    --------------
    You are trading Vietnamese equities.
    Typical market characteristics:
    
    - Retail investor dominated
    - Momentum and sentiment driven
    - Strong reactions to VNINDEX trend
    - Liquidity concentration in financial and brokerage stocks
    
    Portfolio Status
    ----------------
    Cash Available: 100,000,000 VND
    Current Positions:
    None
    
    Risk Rules
    ----------
    - Maximum risk per trade: 2% of total portfolio
    - Minimum risk/reward ratio: 1:2
    - Avoid entering trades in unclear trend
    - Prefer trades aligned with overall market direction
    
    Market Data
    -----------
    Price (last session): 24,900
    
    Recent Price Action:
    - 5 day trend: unknown
    - 20 day trend: unknown
    
    Technical Indicators:
    RSI: unknown
    MACD: unknown
    Volume trend: unknown
    
    Support / Resistance
    --------------------
    Support levels: unknown
    Resistance levels: unknown
    
    Task
    ----
    Perform the following analysis step by step:
    
    1. Market Context Analysis
    Evaluate whether the current market environment favors buying, selling, or staying neutral.
    
    2. Trend Analysis
    Determine whether the stock is in:
    - Uptrend
    - Downtrend
    - Sideways
    
    3. Technical Indicator Analysis
    Evaluate momentum and signals from technical indicators.
    
    4. Support / Resistance Evaluation
    Identify key levels that affect trade entry or exit.
    
    5. Risk / Reward Assessment
    Estimate potential entry, stop loss, and take profit levels.
    Ensure the trade satisfies the risk rules.
    
    6. Final Decision
    Choose one action:
    
    BUY
    SELL
    HOLD
    
    Output Format (JSON only)
    -------------------------
    
    {
      "symbol": "MBS",
      "decision": "BUY | SELL | HOLD",
      "confidence": 0-1,
      "entry_price": number,
      "stop_loss": number,
      "take_profit": number,
      "risk_reward_ratio": number,
      "reasoning": "clear explanation of the trade idea",
      "market_trend": "bullish | bearish | neutral"
    }
"""

trader_agent = Agent(
    name="Agent Trader",
    instructions=INSTRUCTION,
    model=TRADER_MODEL
)

async def ai_trader_run():
    message = MESSAGE
    with trace("AI Trader"):
        result = await Runner.run(trader_agent, message)
        print(result.final_output)

async def main():
    await ai_trader_run()

if __name__ == '__main__':
    asyncio.run(main())