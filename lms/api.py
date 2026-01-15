from ninja import Router
from django.contrib.auth import authenticate, get_user_model

from .schemas import (
    RegisterSchema,
    LoginSchema,
    TokenResponseSchema,
    CourseCreateSchema,
    CourseResponseSchema,
)
from .auth_utils import create_access_token
from .jwt_auth import JWTAuth

from django.core.cache import cache
from .models import Course
from .rbac import admin_or_dosen

from django.http import HttpResponse
from .rate_limit import rate_limit

router = Router()
User = get_user_model()

@router.post("/auth/register", response={201: dict, 400: dict})
def register(request, payload: RegisterSchema):
    if User.objects.filter(username=payload.username).exists():
        return 400, {"message": "Username already exists"}

    user = User.objects.create_user(
        username=payload.username,
        password=payload.password,
        role=payload.role
    )

    return 201, {
        "id": user.id,
        "username": user.username,
        "role": user.role
    }

@router.post("/auth/login", response={200: TokenResponseSchema, 401: dict})
@rate_limit("login", limit=3, timeout=60)
def login(request, payload: LoginSchema):
    user = authenticate(
        username=payload.username,
        password=payload.password
    )

    if not user:
        return 401, {"message": "Invalid credentials"}

    token = create_access_token({
        "user_id": user.id,
        "role": user.role
    })

    return {
        "access_token": token
    }

@router.get("/courses", response=list[CourseResponseSchema])
def get_courses(request):
    cache_key = "courses_list"
    cached = cache.get(cache_key)

    if cached:
        print("CACHE HIT")
        return cached

    print("CACHE MISS")
    courses = Course.objects.select_related("instructor").all()

    result = [
        {
            "id": c.id,
            "title": c.title,
            "description": c.description,
            "instructor": c.instructor.username,
        }
        for c in courses
    ]

    cache.set(cache_key, result, timeout=60)
    return result



@router.post(
    "/courses",
    auth=JWTAuth(),
    response={201: CourseResponseSchema, 403: dict}
)
def create_course(request, payload: CourseCreateSchema):
    admin_or_dosen(request.auth)

    course = Course.objects.create(
        title=payload.title,
        description=payload.description,
        instructor=request.auth   # ⬅️ INI KUNCI
    )

    cache.delete("courses_list")

    return 201, {
        "id": course.id,
        "title": course.title,
        "description": course.description,
        "instructor": course.instructor.username
    }



@router.delete(
    "/courses/{course_id}",
    auth=JWTAuth(),
    response={204: None, 403: dict, 404: dict}
)
def delete_course(request, course_id: int):
    admin_or_dosen(request.auth)

    try:
        course = Course.objects.get(id=course_id)
        course.delete()
        cache.delete("courses_list")
        return HttpResponse(status=204)
    except Course.DoesNotExist:
        return 404,{"message": "Course not found"}

@router.get("/session-test")
def session_test(request):
    count = request.session.get("count", 0)
    request.session["count"] = count + 1

    return {
        "message": "Session active",
        "counter": request.session["count"]
    }


#from ninja import Router
#from .models import Course
#from .schemas import CourseSchema, CourseCreateSchema
#from .jwt_auth import JWTAuth

#router = Router()

# @router.get("/courses", response=list[CourseSchema])
# def list_courses(request):
#     return Course.objects.all()

# @router.post("/courses", auth=JWTAuth())
# def create_course(request, data: CourseCreateSchema):
#     return Course.objects.create(**data.dict())
