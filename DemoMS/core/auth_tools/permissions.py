# # from rest_framework.request import Request
# # from rest_framework.permissions import BasePermission
# from fastapi import Depends, Request, status
# from ProjectNameMS.core.auth_tools.loaders import ActorModel
# # from core.auth_tools.loaders import user_proxy_checking
# from .loaders import current_user
# from abc import ABC, abstractmethod
# from fastapi.exceptions import HTTPException
# import logging
#
# logger = logging.getLogger(__name__)
#
#
# # TODO: MODIFY FOR YOUR PROJECT
#
# # class OrPermission:
# #     @classmethod
# #     def Or(cls, *permission_classes: type[BasePermission]) -> type[BasePermission]:
# #         class CombinedPermission(BasePermission):
# #             def __init__(self):
# #                 self.permission_classes = [perm() for perm in permission_classes]
# #
# #             def has_permission(self, request, view):
# #                 return any(
# #                     permission.has_permission(request, view)
# #                     for permission in self.permission_classes
# #                 )
# #
# #             def has_object_permission(self, request, view, obj):
# #                 return any(
# #                     permission.has_object_permission(request, view, obj)
# #                     for permission in self.permission_classes
# #                 )
# #
# #         return CombinedPermission
#
# class IPermission(ABC):
#     @abstractmethod
#     def check_access(self, request: Request):
#         """Function for check permission access (every driven class must impeliment)
#
#         Args:
#             request (Request): request for get user information
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise NotImplementedError
#
#     @abstractmethod
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise NotImplementedError
#
#
# class PermissionChecker:
#     def __init__(self, p: IPermission):
#         self.__permission = p
#
#     def check(self, request: Request):
#         """Function for call defined service check_access function
#
#         Args:
#             request (Request): request
#         """
#         print(f"------------check-------------")
#         self.__permission.check_access(request)
#
#
# # class IsAnonymous(BasePermission):
# #     def has_permission(self, request: Request, view) -> bool:
# #         return True
#
# class IsAnonymous(IPermission):
#     def check_access(self, request: Request):
#         return True
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsAuthenticated(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 (
# #                         user_permission.profile.permissions.is_user
# #                         and user_permission.profile.type == 1
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_admin
# #                         and user_permission.profile.type == 2
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_university
# #                         and user_permission.profile.type == 4
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_industry
# #                         and user_permission.profile.type == 5
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_business
# #                         and user_permission.profile.type == 6
# #                 )
# #         )
#
# def check_permission(fn):
#     def wrapper(request: Request = Depends()):
#         user = current_user(request)
#         if not user:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Unauthorized")
#         return fn(user)
#
#     return wrapper
#
#
# class IsAuthenticated(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user
#                 and (
#                         (user.profile.permissions.is_user and user.profile.type == 1)
#                         or (user.profile.permissions.is_admin and user.profile.type == 2)
#                         or (user.profile.permissions.is_university and user.profile.type == 4)
#                         or (user.profile.permissions.is_industry and user.profile.type == 5)
#                         or (user.profile.permissions.is_business and user.profile.type == 6)
#                 )
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsActor(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 (
# #                         user_permission.profile.permissions.is_user
# #                         and user_permission.profile.type == 1
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_university
# #                         and user_permission.profile.type == 4
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_industry
# #                         and user_permission.profile.type == 5
# #                 )
# #                 or (
# #                         user_permission.profile.permissions.is_business
# #                         and user_permission.profile.type == 6
# #                 )
# #         )
# # @check_permission
# # def is_actor(user: ActorModel):
# #     return user.profile.permissions.is_user and user.profile.type in {1, 4, 5, 6}
# class IsActor(IPermission):
#
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user
#                 and (
#                         (user.profile.permissions.is_user and user.profile.type == 1)
#                         or (user.profile.permissions.is_university and user.profile.type == 4)
#                         or (user.profile.permissions.is_industry and user.profile.type == 5)
#                         or (user.profile.permissions.is_business and user.profile.type == 6)
#                 )
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsUser(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_user
# #                 and user_permission.profile.type == 1
# #         )
# # @check_permission
# # def IsUser(user: ActorModel):
# #     return user.profile.permissions.is_user and user.profile.type == 1
# class IsUser(IPermission):
#
#     def check_access(self, request: Request):
#         logger.info(f"................check_access.................")
#         try:
#             print(f"------request:{request}")
#             # user: ActorModel = request.state.user
#             user: ActorModel = request.user
#             print(f"user:{user}")
#             if not (user and (user.profile.permissions.is_user and user.profile.type == 1)):
#                 return self._does_not_have_access()
#         except Exception as e:
#             raise Exception(f"error:{e}")
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         print(f"----------_does_not_have_access-----------------------")
#         raise HTTPException(status_code=401)
#
#
# # class IsAdmin(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_admin
# #                 and user_permission.profile.type == 2
# #         )
# # @check_permission
# # def is_admin(user: ActorModel):
# #     return user.profile.permissions.is_admin and user.profile.type == 2
# class IsAdmin(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user and (user.profile.permissions.is_admin and user.profile.type == 2)
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsTopAdmin(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_admin
# #                 and user_permission.profile.type == 2
# #                 and int(user_permission.id) == 2
# #         )
# # @check_permission
# # def is_top_admin(user: ActorModel):
# #     return is_admin(user) and int(user.id) == 2
# class IsTopAdmin(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user
#                 and (
#                         user.profile.permissions.is_admin
#                         and user.profile.type == 2
#                         and int(user.id) == 2
#                 )
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsUniversity(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_university
# #                 and user_permission.profile.type == 4
# #         )
# # @check_permission
# # def is_university(user: ActorModel):
# #     return user.profile.permissions.is_university and user.profile.type == 4
# class IsUniversity(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user and (user.profile.permissions.is_university and user.profile.type == 4)
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsIndustry(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_industry
# #                 and user_permission.profile.type == 5
# #         )
# # @check_permission
# # def is_industry(user: ActorModel):
# #     return user.profile.permissions.is_industry and user.profile.type == 5
# class IsIndustry(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user and (user.profile.permissions.is_industry and user.profile.type == 5)
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
#
#
# # class IsBusiness(BasePermission):
# #     @user_proxy_checking
# #     def has_permission(self, request: Request, view) -> bool:
# #         user_permission: ActorModel = request.user
# #         return (
# #                 user_permission.profile.permissions.is_business
# #                 and user_permission.profile.type == 6
# #         )
# # @check_permission
# # def is_business(user: ActorModel):
# #     return user.profile.permissions.is_business and user.profile.type == 6
#
# class IsBusiness(IPermission):
#     def check_access(self, request: Request):
#         user: ActorModel = request.state.user
#         if not (
#                 user and (user.profile.permissions.is_business and user.profile.type == 6)
#         ):
#             return self._does_not_have_access()
#
#     def _does_not_have_access(self):
#         """Raises access denied error
#
#         Raises:
#             NotImplementedError: if the driven class didn't implement the function
#         """
#         raise HTTPException(status_code=401)
