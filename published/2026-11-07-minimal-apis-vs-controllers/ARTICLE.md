# Minimal APIs versus controllers

Both styles can coexist in ASP.NET Core. Minimal APIs map handlers directly. Controllers group actions using classes and routing attributes, integrating naturally with MVC conventions and filters. Register controllers with AddControllers and map them with MapControllers; mapping alone does not register the needed services. The [sample](sample/) hosts both styles in one app. Pick a style based on maintainability and required conventions, not an assumption that one is always faster.
