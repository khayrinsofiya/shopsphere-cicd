# ShopSphere Product Catalogue - CI/CD Pipeline (ITNB4634 CLOUD COMPUTING ARCHITECTURE)

Simple product catalogue representing ShopSphere's e-commerce operations, used to demonstrate a GitHub Actions CI/CD pipeline. (NURKHAYRIN SOFIYA BVBINTI MOHD FADZHIL)

## Run locally
```
python app/server.py        # open http://127.0.0.1:8001
python scripts/validate.py  # build/validation stage
python -m unittest discover -s tests -v
```

## Pipeline (.github/workflows/ci-cd.yml)
1. **Trigger** - push to `main` (or manual run).
2. **CI - Validate & Test** - checks required files and syntax, then runs the unit tests.
3. **CD - Package & Publish** - `needs: build-and-test`, so it runs only if CI passes. Zips the app and uploads it as a downloadable artifact (Actions run page -> Artifacts).
