FAVORITE_MASTERS_KEY = 'favorite_masters'

def get_favorite_masters(request):
    return request.session.get(FAVORITE_MASTERS_KEY, [])

def get_count_of_favorite_masters(request):
    return len(get_favorite_masters(request))

def add_master_to_favorites(request, master_id):
    favoriteIds = get_favorite_masters(request)
    if master_id not in favoriteIds:
        favoriteIds.append(master_id)
        request.session[FAVORITE_MASTERS_KEY] = favoriteIds
    request.session.modified = True

def remove_master_from_favorites(request, master_id):
    favoriteIds = get_favorite_masters(request)
    if master_id in favoriteIds:
        favoriteIds.remove(master_id)
        request.session[FAVORITE_MASTERS_KEY] = favoriteIds
    request.session.modified = True