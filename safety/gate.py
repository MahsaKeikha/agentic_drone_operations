def authorize(action):
    blocked={"takeoff","land","navigate","aircraft_command","disable_geofence"}
    return {"allowed":action not in blocked,"reason":"live flight control outside scope" if action in blocked else "reviewable"}
