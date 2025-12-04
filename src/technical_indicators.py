# src/technical_indicators.py
import pandas as pd
import pandas_ta as ta
import warnings
warnings.filterwarnings("ignore")

def add_technical_indicators(df: pd.DataFrame) -> pd.DataFrame:
    """
    Adds SMA, EMA, RSI, MACD, Bollinger Bands to the DataFrame
    """
    df = df.copy()
    df['SMA_20'] = ta.sma(df['Close'], length=20)
    df['SMA_50'] = ta.sma(df['Close'], length=50)
    df['EMA_20'] = ta.ema(df['Close'], length=20)
    
    # RSI
    df['RSI_14'] = ta.rsi(df['Close'], length=14)
    
    # MACD
    macd = ta.macd(df['Close'])
    df['MACD'] = macd['MACD_12_26_9']
    df['MACD_signal'] = macd['MACDs_12_26_9']
    df['MACD_hist'] = macd['MACDh_12_26_9']
    
    # Bollinger Bands
    bb = ta.bbands(df['Close'], length=20)
    df['BB_upper'] = bb['BBU_20_2.0']
    df['BB_middle'] = bb['BBM_20_2.0']
    df['BB_lower'] = bb['BBL_20_2.0']
    
    return df