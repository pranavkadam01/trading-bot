import hashlib
import hmac
import time
import requests
from urllib.parse import urlencode
import logging

logger = logging.getLogger(__name__)

class BinanceFuturesClient:
    def __init__(self, api_key: str, api_secret: str, base_url="https://testnet.binancefuture.com"):
        self.api_key = api_key
        self.api_secret = api_secret
        self.base_url = base_url
        self.session = requests.Session()
        self.session.headers.update({
            "X-MBX-APIKEY": self.api_key
        })

    def _generate_signature(self, query_string: str) -> str:
        return hmac.new(
            self.api_secret.encode("utf-8"),
            query_string.encode("utf-8"),
            hashlib.sha256
        ).hexdigest()

    def post(self, endpoint: str, params: dict = None):
        if params is None:
            params = {}
        
        # Remove None values
        params = {k: v for k, v in params.items() if v is not None}
        
        params['timestamp'] = int(time.time() * 1000)
        query_string = urlencode(params)
        signature = self._generate_signature(query_string)
        
        url_with_query = f"{self.base_url}{endpoint}?{query_string}&signature={signature}"
        
        logger.info(f"API Request: POST {endpoint}")
        # Debug level to avoid logging keys directly into standard log file unless specifically requested
        logger.debug(f"Request Params: {params}")
        
        try:
            response = self.session.post(url_with_query)
            logger.info(f"API Response Status: {response.status_code}")
            
            response.raise_for_status()
            data = response.json()
            logger.info(f"API Response Body: {data}")
            return data
            
        except requests.exceptions.HTTPError as e:
            logger.error(f"API HTTP Error: {e.response.status_code}")
            logger.error(f"API Error Response: {e.response.text}")
            raise RuntimeError(f"API Request Failed: {e.response.text}")
        except requests.exceptions.RequestException as e:
            logger.error(f"API Network Error: {e}")
            raise RuntimeError(f"Network Error: {str(e)}")
