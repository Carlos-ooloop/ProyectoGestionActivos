class AssetAlreadyExists(Exception):
    pass
class AssetNotFound(Exception):
    pass
class AssetAlreadyAssigned(Exception):
    pass
class AssetNotAssigned(Exception):
    pass
class AssetInactive(Exception):
    pass
class AssetAlreadyActive(Exception):
    pass

class AssetModelNotFound(Exception):
    pass

class AssetLocationNotFound(Exception):
    pass

class AssetStatusNotFound(Exception):
    pass

class AssetTypeNotFound(Exception):
    pass