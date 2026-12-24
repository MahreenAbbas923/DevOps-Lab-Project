# Build Stage
FROM mcr.microsoft.com/dotnet/sdk:7.0 AS build

WORKDIR /source

COPY Worker.csproj .

RUN dotnet restore Worker.csproj

COPY Program.cs .

RUN dotnet publish Worker.csproj -c Release \
    -o /app --no-restore

# Runtime Stage
FROM mcr.microsoft.com/dotnet/runtime:7.0

WORKDIR /app

COPY --from=build /app .

ENTRYPOINT ["dotnet", "Worker.dll"]
