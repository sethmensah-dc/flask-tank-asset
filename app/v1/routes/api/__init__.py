from app.v1.routes.api.api_routes import api
from app.v1.routes.api.asset import asset_api
from app.v1.routes.api.company import company_api
from app.v1.routes.api.farm import farm_api
from app.v1.routes.api.data_import import data_import_api


__ALL__ = [api, asset_api, company_api, farm_api, data_import_api]