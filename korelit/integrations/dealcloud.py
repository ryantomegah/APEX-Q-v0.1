# korelit/integrations/dealcloud.py
from collections import namedtuple

DealContext = namedtuple("DealContext", ["id", "documents"])

class DealCloudAPI:
    async def get_deal_pipeline(self, deal_id):
        print(f"Getting deal pipeline for deal {deal_id} from DealCloud")
        return DealContext(id=deal_id, documents=["doc1.pdf", "doc2.xlsx"])

dealcloud_api = DealCloudAPI()
