from functools import wraps
from django.contrib.auth.decorators import user_passes_test
from django.http import HttpResponseForbidden
from django.shortcuts import redirect


def admin_required(view_func):
    @wraps(view_func)
    def _wrapped_view(request, *args, **kwargs):
        if request.user.is_staff:
            return view_func(request, *args, **kwargs)
        else:
            return HttpResponseForbidden(
                "Vous n'avez pas le deroit pour accéder à cette page."
            )

    return user_passes_test(lambda u: u.is_authenticated)(_wrapped_view)


def notLoggedUsers(view_func):
    def wrapper_func(request, *args, **kwargs):
        if request.user.is_authenticated:
            return redirect("ajouter-equipement")
        else:
            return view_func(request, *args, **kwargs)

    return wrapper_func
