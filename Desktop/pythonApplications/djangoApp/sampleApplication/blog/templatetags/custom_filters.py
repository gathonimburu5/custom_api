from django import template

register = template.Library()

@register.filter
def maskPhone(phone):
    if not phone:
        return "N/A"
    
    phone = str(phone).strip().replace(" ", "").replace("+", "")

    if not phone.isdigit():
        return "N/A"

    # Kenya format handling (2547XXXXXXXX)
    if phone.startswith("254") and len(phone) >= 10:
        return phone[:6] + "***" + phone[-3:]

    # General format
    if len(phone) >= 7:
        return phone[:4] + "***" + phone[-3:]

    return phone