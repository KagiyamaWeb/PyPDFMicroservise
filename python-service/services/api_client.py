import requests
from typing import Dict, Any, Optional
from config import Config


class NodeAPIClient:
    def __init__(self):
        self.base_url = Config.NODE_API_BASE_URL
        self.token = Config.NODE_API_TOKEN
        self.session = requests.Session()
        
        if self.token:
            self.session.headers.update({
                'Authorization': f'Bearer {self.token}',
                'Content-Type': 'application/json'
            })
        else:
            self.session.headers.update({
                'Content-Type': 'application/json'
            })
    
    def get_student_by_id(self, student_id: int) -> Optional[Dict[str, Any]]:
        """
        Fetch student data from Node.js backend API
        Endpoint: GET /api/v1/students/:id
        """
        try:
            url = f"{self.base_url}/api/v1/students/{student_id}"
            response = self.session.get(url, timeout=10)
            
            if response.status_code == 200:
                return response.json()
            elif response.status_code == 404:
                return None
            else:
                response.raise_for_status()
                
        except requests.exceptions.RequestException as e:
            print(f"Error fetching student data: {e}")
            return None
    
    def health_check(self) -> bool:
        """
        Check if Node.js API is accessible
        """
        try:
            response = self.session.get(f"{self.base_url}/api/v1/dashboard", timeout=5)
            return response.status_code in [200, 401, 403]
        except requests.exceptions.RequestException:
            return False
