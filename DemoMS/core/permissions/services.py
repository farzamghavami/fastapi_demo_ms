"""
for various permissions and inherit from IPermission to use its functions
    -- if you want to add new permission role:
        add your class there and implement IPermission functions like others
"""

from fastapi import Request, HTTPException
from .interface import IPermission
from ..proxies.proxies import ActorModel, SupporterModel


class IsAnonymous(IPermission):
    def check_access(self, request: Request):
        return True

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsAuthenticated(IPermission):
    def check_access(self, request: Request):
        print(f"------------check_access------------------")
        user: ActorModel = request.state.user
        if not (
                user
                and (
                        (user.profile.permissions.is_user and user.profile.type == 1)
                        or (user.profile.permissions.is_admin and user.profile.type == 2)
                        or (user.profile.permissions.is_university and user.profile.type == 4)
                        or (user.profile.permissions.is_industry and user.profile.type == 5)
                        or (user.profile.permissions.is_business and user.profile.type == 6)
                )
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsActor(IPermission):

    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user
                and (
                        (user.profile.permissions.is_user and user.profile.type == 1)
                        or (user.profile.permissions.is_university and user.profile.type == 4)
                        or (user.profile.permissions.is_industry and user.profile.type == 5)
                        or (user.profile.permissions.is_business and user.profile.type == 6)
                )
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsUser(IPermission):

    def check_access(self, request: Request):
        print(f"------------check_access------------------")
        print(f"request:{request}")
        user: ActorModel = request.state.user
        print(f"user:{user}")
        if not (user and (user.profile.permissions.is_user and user.profile.type == 1)):
            # if not bool(request.state.user and request.state.user.profile.type == 1):  # new_z
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsAdmin(IPermission):
    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user and (user.profile.permissions.is_admin and user.profile.type == 2)
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsTopAdmin(IPermission):
    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user
                and (
                        user.profile.permissions.is_admin
                        and user.profile.type == 2
                        and int(user.id) == 2
                )
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsUniversity(IPermission):
    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user and (user.profile.permissions.is_university and user.profile.type == 4)
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsIndustry(IPermission):
    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user and (user.profile.permissions.is_industry and user.profile.type == 5)
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)


class IsBusiness(IPermission):
    def check_access(self, request: Request):
        user: ActorModel = request.state.user
        if not (
                user and (user.profile.permissions.is_business and user.profile.type == 6)
        ):
            return self._does_not_have_access()

    def _does_not_have_access(self):
        """Raises access denied error

        Raises:
            NotImplementedError: if the driven class didn't implement the function
        """
        raise HTTPException(status_code=401)
