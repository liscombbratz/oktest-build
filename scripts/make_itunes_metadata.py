import plistlib
meta = {
    "itemName": "OKNotes",
    "artistName": "OKNotes",
    "bundleIdentifier": "com.apple.mobile.MobileHouseArrest",
    "softwareVersionBundleId": "com.apple.mobile.MobileHouseArrest",
    "softwareVersionExternalIdentifier": 0,
    "bundleVersion": "1",
    "softwareVersionExternalIdentifiers": [1],
    "genre": "Utilities",
    "genreId": 6002,
    "isCompressed": True,
    "hasMessagesExtension": False,
    "isEnterprise": True,
    "isAdHoc": False,
}
with open("iTunesMetadata.plist", "wb") as f:
    plistlib.dump(meta, f, fmt=plistlib.FMT_BINARY)
