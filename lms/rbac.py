from ninja.errors import HttpError


def admin_or_dosen(user):
    if user.role not in ["admin", "dosen"]:
        raise HttpError(403, "Forbidden: Admin/Dosen only")


def mahasiswa_only(user):
    if user.role != "mahasiswa":
        raise HttpError(403, "Forbidden: Mahasiswa only")

#from ninja.errors import HttpError

#def require_role(roles):
#    def decorator(func):
#        def wrapper(request, *args, **kwargs):
#            if request.user_role not in roles:
#                raise HttpError(403, "Forbidden")
#            return func(request, *args, **kwargs)
#        return wrapper
#    return decorator
