# 0. InvalidStopError Exception 
class InvalidStopError(Exception):
    """Raised when argument is a non-existent stop."""
# 0. InvalidFeedError Exception 
class InvalidFeedError(Exception):
    """Raised when data is not a valid GTFS Realtime feed."""