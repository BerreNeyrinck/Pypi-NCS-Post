
import requests
import logging
import json
import os


logging.basicConfig(level=logging.NOTSET)
handle = "logger"
logger1 = logging.getLogger(handle)

class httpReqObject:


    def post(self, url = "http://example:8080/testEndpoint", JsonFileLocation = "absolute path"):
        """Send a POST request with JSON data from an external file, returns answer if successful"""
        if not os.path.exists(JsonFileLocation):
            self.logger.warning(f"JSON file not found: {JsonFileLocation}")
            return None
            
        if not url:
            self.logger.warning("URL is empty")
            return None
        with open(JsonFileLocation) as f:
            inputJson = json.load(f)
            try:
                resp = requests.post(url=url,json=inputJson,timeout=10)
                jsonInfo = json.loads(resp.content)
                return jsonInfo
            except requests.exceptions.Timeout:
                logger1.exception("Timeout exceeded, stopping connection")
                return None
            except requests.exceptions.RequestException as e:
                logger1.exception(f"Request failed: {e}")
                return None
            except json.JSONDecodeError as e:
                logger1.exception(f"Invalid JSON in response: {e}")
                return None