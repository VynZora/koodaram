from django import template

register = template.Library()

@register.filter
def optimized(url, width=None):
    if not url:
        return url
    params = "f_auto,q_auto"
    if width:
        params += f",w_{width},c_limit"
    return url.replace("/upload/", f"/upload/{params}/", 1)