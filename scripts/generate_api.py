import sys
import os
import inspect
from sqlalchemy import inspect as sqla_inspect
import importlib

def generate_schema_for_model(model_name, model_class):
    mapper = sqla_inspect(model_class)
    
    python_type_map = {
        'Integer': 'int',
        'Float': 'float',
        'String': 'str',
        'Text': 'str',
        'Boolean': 'bool',
        'DateTime': 'datetime',
        'Date': 'date',
        'Time': 'time',
        'Numeric': 'float',
        'BigInteger': 'int',
        'JSON': 'Any',
        'JSONB': 'Any',
        'BYTEA': 'bytes',
        'Geometry': 'Any',
    }
    
    fields = []
    imports = set(['from typing import Optional, Any', 'from pydantic import BaseModel, ConfigDict'])
    
    for column in mapper.columns:
        col_type = type(column.type).__name__
        py_type = python_type_map.get(col_type, 'str')
        
        if py_type in ('datetime', 'date', 'time'):
            imports.add(f'from datetime import {py_type}')
            
        fields.append({
            'name': column.name,
            'type': py_type,
            'nullable': column.nullable,
            'primary_key': column.primary_key,
            'has_server_default': column.server_default is not None or column.default is not None,
        })
    
    # Identify the primary key column name
    pk_columns = [f for f in fields if f['primary_key']]
    pk_name = pk_columns[0]['name'] if pk_columns else 'id'
    pk_type = pk_columns[0]['type'] if pk_columns else 'int'

    # Auto fields: PK and any field with server_default/default (timestamps, sequences etc)
    auto_field_names = {f['name'] for f in fields if f['primary_key'] or f['has_server_default']}

    schema_code = ""
    # Base Schema — exclude pk and auto-generated fields
    schema_code += f"class {model_name}Base(BaseModel):\n"
    base_fields = [f for f in fields if f['name'] not in auto_field_names]
    if not base_fields:
        schema_code += "    pass\n"
    else:
        for field in base_fields:
            if field['nullable']:
                schema_code += f"    {field['name']}: Optional[{field['type']}] = None\n"
            else:
                schema_code += f"    {field['name']}: {field['type']}\n"
        
    # Create Schema
    schema_code += f"\nclass {model_name}Create({model_name}Base):\n    pass\n"
    
    # Update Schema — all optional
    schema_code += f"\nclass {model_name}Update(BaseModel):\n"
    if not base_fields:
        schema_code += "    pass\n"
    else:
        for field in base_fields:
            schema_code += f"    {field['name']}: Optional[{field['type']}] = None\n"
    
    # InDB Schema — includes pk and auto-generated fields
    schema_code += f"\nclass {model_name}InDBBase({model_name}Base):\n"
    schema_code += f"    {pk_name}: Optional[{pk_type}] = None\n"
    for field in fields:
        if field['name'] != pk_name and field['has_server_default']:
            schema_code += f"    {field['name']}: Optional[{field['type']}] = None\n"
    schema_code += f"    model_config = ConfigDict(from_attributes=True)\n"
    
    # Response Schema
    schema_code += f"\nclass {model_name}({model_name}InDBBase):\n    pass\n"
    
    return schema_code, imports

def generate_crud(model_name):
    snake_case = "".join(['_'+c.lower() if c.isupper() else c for c in model_name]).lstrip('_')
    
    code = f"from app.crud.base import CRUDBase\n"
    code += f"from app.models.models import {model_name}\n"
    code += f"from app.schemas.schemas import {model_name}Create, {model_name}Update\n\n"
    
    code += f"class CRUD{model_name}(CRUDBase[{model_name}, {model_name}Create, {model_name}Update]):\n"
    code += f"    pass\n\n"
    
    code += f"{snake_case} = CRUD{model_name}({model_name})\n"
    
    return code

def generate_api(model_name):
    snake_case = "".join(['_'+c.lower() if c.isupper() else c for c in model_name]).lstrip('_')
    
    code = f"from typing import Any, List\n"
    code += f"from fastapi import APIRouter, Depends, HTTPException\n"
    code += f"from sqlalchemy.ext.asyncio import AsyncSession\n\n"
    
    code += f"from app.api import deps\n"
    code += f"from app.models.models import User\n"
    code += f"from app.crud.crud_{snake_case} import {snake_case}\n"
    code += f"from app.schemas.schemas import {model_name}, {model_name}Create, {model_name}Update\n\n"
    
    code += f"router = APIRouter()\n\n"
    
    code += f"@router.get('/', response_model=List[{model_name}])\n"
    code += f"async def read_{snake_case}s(\n"
    code += f"    db: AsyncSession = Depends(deps.get_db),\n"
    code += f"    skip: int = 0,\n"
    code += f"    limit: int = 100,\n"
    code += f"    current_user: User = Depends(deps.get_current_user),\n"
    code += f") -> Any:\n"
    code += f"    \"\"\"Retrieve {model_name}s.\"\"\"\n"
    code += f"    items = await {snake_case}.get_multi(db, skip=skip, limit=limit)\n"
    code += f"    return items\n\n"
    
    code += f"@router.post('/', response_model={model_name})\n"
    code += f"async def create_{snake_case}(\n"
    code += f"    *, db: AsyncSession = Depends(deps.get_db),\n"
    code += f"    item_in: {model_name}Create,\n"
    code += f"    current_user: User = Depends(deps.get_current_user),\n"
    code += f") -> Any:\n"
    code += f"    \"\"\"Create new {model_name}.\"\"\"\n"
    code += f"    item = await {snake_case}.create(db, obj_in=item_in)\n"
    code += f"    return item\n\n"
    
    code += f"@router.put('/{{id}}', response_model={model_name})\n"
    code += f"async def update_{snake_case}(\n"
    code += f"    *, db: AsyncSession = Depends(deps.get_db),\n"
    code += f"    id: int,\n"
    code += f"    item_in: {model_name}Update,\n"
    code += f"    current_user: User = Depends(deps.get_current_user),\n"
    code += f") -> Any:\n"
    code += f"    \"\"\"Update an existing {model_name}.\"\"\"\n"
    code += f"    item = await {snake_case}.get(db=db, id=id)\n"
    code += f"    if not item:\n"
    code += f"        raise HTTPException(status_code=404, detail='{model_name} not found')\n"
    code += f"    item = await {snake_case}.update(db=db, db_obj=item, obj_in=item_in)\n"
    code += f"    return item\n\n"
    
    code += f"@router.get('/{{id}}', response_model={model_name})\n"
    code += f"async def read_{snake_case}(\n"
    code += f"    *, db: AsyncSession = Depends(deps.get_db),\n"
    code += f"    id: int,\n"
    code += f"    current_user: User = Depends(deps.get_current_user),\n"
    code += f") -> Any:\n"
    code += f"    \"\"\"Get {model_name} by ID.\"\"\"\n"
    code += f"    item = await {snake_case}.get(db=db, id=id)\n"
    code += f"    if not item:\n"
    code += f"        raise HTTPException(status_code=404, detail='{model_name} not found')\n"
    code += f"    return item\n\n"
    
    code += f"@router.delete('/{{id}}', response_model={model_name})\n"
    code += f"async def delete_{snake_case}(\n"
    code += f"    *, db: AsyncSession = Depends(deps.get_db),\n"
    code += f"    id: int,\n"
    code += f"    current_user: User = Depends(deps.get_current_user),\n"
    code += f") -> Any:\n"
    code += f"    \"\"\"Delete a {model_name}.\"\"\"\n"
    code += f"    item = await {snake_case}.get(db=db, id=id)\n"
    code += f"    if not item:\n"
    code += f"        raise HTTPException(status_code=404, detail='{model_name} not found')\n"
    code += f"    item = await {snake_case}.remove(db=db, id=id)\n"
    code += f"    return item\n"

    return code

def inject_router(model_name):
    snake_case = "".join(['_'+c.lower() if c.isupper() else c for c in model_name]).lstrip('_')
    api_file = os.path.join('app', 'api', 'api_v1', 'api.py')
    
    with open(api_file, 'r') as f:
        content = f.read()
        
    router_import = f"from app.api.api_v1.endpoints import {snake_case}\n"
    router_include = f"api_router.include_router({snake_case}.router, prefix='/{snake_case}s', tags=['{snake_case}s'])\n"
    
    if router_import in content:
        print(f"Router for {model_name} already injected.")
        return
        
    marker = "# --- Generator Marker ---\n"
    if marker in content:
        content = content.replace(marker, f"{router_import}{marker}{router_include}")
        with open(api_file, 'w') as f:
            f.write(content)
        print(f"Successfully injected router for {model_name} into api.py")
    else:
        print("Marker not found in api.py, couldn't inject router.")

def reset_api_router(project_root):
    api_file = os.path.join(project_root, 'app', 'api', 'api_v1', 'api.py')
    with open(api_file, 'w') as f:
        f.write("from fastapi import APIRouter\n\napi_router = APIRouter()\n\n# --- Generator Marker ---\n# Do not remove the line above. The generator injects routers here.\n")

def process_all_models():
    project_root = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
    sys.path.insert(0, project_root)
    
    try:
        from app.models import models
        from app.db.base_class import Base
    except ImportError as e:
        print(f"Error importing models or base class: {e}")
        return

    # Clear old api.py to start fresh
    reset_api_router(project_root)

    print("Generating Boilerplate for all models in app.models.models...")
    
    all_imports = set()
    all_schemas = []
    generated_count = 0
    
    # Iterate over classes in the models file
    # Models that have custom implementations — skip CRUD/API overwrite for these
    PROTECTED_MODELS = {'User'}

    for name, obj in inspect.getmembers(models, inspect.isclass):
        if obj.__module__ == 'app.models.models' and issubclass(obj, Base) and obj is not Base:
            print(f"\nProcessing {name}...")
            
            snake_case = "".join(['_'+c.lower() if c.isupper() else c for c in name]).lstrip('_')
            
            # Sub-schema generation (always regenerated)
            schema_chunk, sub_imports = generate_schema_for_model(name, obj)
            all_imports.update(sub_imports)
            all_schemas.append(schema_chunk)
            
            if name in PROTECTED_MODELS:
                print(f" - Skipping CRUD/API overwrite for protected model: {name}")
                inject_router(name)
                generated_count += 1
                continue
            
            # CRUD generation
            crud_code = generate_crud(name)
            crud_path = os.path.join(project_root, 'app', 'crud', f"crud_{snake_case}.py")
            with open(crud_path, 'w') as f:
                f.write(crud_code)
            print(f" - Created CRUD   : {crud_path}")
            
            # API generation
            api_code = generate_api(name)
            api_path = os.path.join(project_root, 'app', 'api', 'api_v1', 'endpoints', f"{snake_case}.py")
            with open(api_path, 'w') as f:
                f.write(api_code)
            print(f" - Created API    : {api_path}")
            
            inject_router(name)
            generated_count += 1
            
    # Write combined schemas to app/schemas/schemas.py
    if generated_count > 0:
        schema_path = os.path.join(project_root, 'app', 'schemas', 'schemas.py')
        
        token_schemas = """
class Token(BaseModel):
    access_token: str
    token_type: str

class TokenPayload(BaseModel):
    sub: Optional[str] = None
"""
        with open(schema_path, 'w') as f:
            f.write("\n".join(all_imports) + "\n\n")
            f.write("\n\n".join(all_schemas))
            f.write(token_schemas)
        print(f"\nCreated unified schema file at: {schema_path}")
        
    print(f"\nFinished processing {generated_count} models!")


def main():
    if len(sys.argv) < 2 or sys.argv[1] != "--all":
        print("Usage: python scripts/generate_api.py --all")
        print("Note: This generator now reads exclusively from 'app.models.models'.")
        sys.exit(1)
        
    process_all_models()

if __name__ == '__main__':
    main()
