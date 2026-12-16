def default_param(default="Aice"):
    return default

no_override = default_param()
override = default_param("Community")
print(f"No override {no_override}")
print(f"Override {override}")
