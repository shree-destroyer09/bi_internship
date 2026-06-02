import sys
try:
    import bq_helper
    import plotly
    print('OK')
except Exception as e:
    print('ERROR', type(e).__name__, e)
    sys.exit(2)
