def user_type(request):
    """Add user type information to all templates"""
    is_vendor = False
    if request.user.is_authenticated:
        is_vendor = hasattr(request.user, 'vendor')
    
    return {
        'is_vendor': is_vendor
    }
