# TODO Swagger Securiry : 1. add this module to your core
from fastapi import FastAPI
from fastapi.routing import APIRoute
# from .permissions.checker import PermissionChecker
# from ProjectNameMS.core.auth_tools.permissions import check_permission # new_z

# TODO Authorization Settings : 7.Start. Update this part
from .jwt.base import JWTBearer


def requires_auth(route: APIRoute) -> bool:
    # if any(
    #     isinstance(dependency.dependency.__self__, PermissionChecker)
    #     for dependency in route.dependencies
    # ):
    #     return True
    for dependency in route.dependencies:
        if (
                isinstance(dependency.dependency, JWTBearer)
                and dependency.dependency.permissions
        ):
            return True

    return False


# TODO Authorization Settings : 7.End


def add_security_schemes(app: FastAPI, openapi_schema: dict):
    openapi_schema["components"]["securitySchemes"] = {
        "UserBearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "JWT token for User endpoints",
        },
        "AdminBearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "JWT token for Admin endpoints",
        },
        "UniversityBearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "JWT token for University endpoints",
        },
        "IndustryBearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "JWT token for Industry endpoints",
        },
        "BusinessBearerAuth": {
            "type": "http",
            "scheme": "bearer",
            "bearerFormat": "JWT",
            "description": "JWT token for Business endpoints",
        },
    }
    for route in app.routes:
        if type(route) == APIRoute:
            tags = route.tags
            result = requires_auth(route)
            if result:
                path = route.path
                for method in route.methods:
                    method_lower = method.lower()
                    if (
                            path in openapi_schema["paths"]
                            and method_lower in openapi_schema["paths"][path]
                    ):
                        method_info = openapi_schema["paths"][path][method_lower]
                        # if any( tag.startswith("Admin") or tag.startswith("Staff")for tag in tags ):
                        #     method_info["security"] = [{"AdminBearerAuth": []}]
                        # elif any(tag.startswith("User") for tag in tags):
                        #     method_info["security"] = [{"UserBearerAuth": []}]

                        if any(tag.startswith("Admin") or tag.startswith("Backend") for tag in tags):
                            method_info["security"] = [{"AdminBearerAuth": []}]
                        elif any(tag.startswith("User") for tag in tags):
                            method_info["security"] = [{"UserBearerAuth": []}]
                        elif any(tag.startswith("University") for tag in tags):
                            method_info["security"] = [{"UniversityBearerAuth": []}]
                        elif any(tag.startswith("Industry") for tag in tags):
                            method_info["security"] = [{"IndustryBearerAuth": []}]
                        elif any(tag.startswith("Business") for tag in tags):
                            method_info["security"] = [{"BusinessBearerAuth": []}]
                        elif any(tag.startswith("All Actor") for tag in tags):
                            method_info["security"] = [{"UserBearerAuth": []}, {"AdminBearerAuth": []},
                                                       {"UniversityBearerAuth": []},
                                                       {"IndustryBearerAuth": []}, {"BusinessBearerAuth": []}]
                        elif any(tag.startswith("SRV/User") for tag in tags):
                            method_info["security"] = [{"UserBearerAuth": []}, {"UniversityBearerAuth": []},
                                                       {"IndustryBearerAuth": []}, {"BusinessBearerAuth": []}]
                        elif any(tag.startswith("SRV/Admin") for tag in tags):
                            method_info["security"] = [{"AdminBearerAuth": []}, {"UniversityBearerAuth": []},
                                                       {"IndustryBearerAuth": []}, {"BusinessBearerAuth": []}]

                        else:
                            method_info["security"] = None

    return openapi_schema
