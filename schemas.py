from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Categories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None


class ReadCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None


class ReadProducts(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[float]=None
    stock_quantity: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True


class Carts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadCarts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class CartProducts(BaseModel):
    cart_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None


class ReadCartProducts(BaseModel):
    cart_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None
    class Config:
        from_attributes = True




class PostCarts(BaseModel):
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutCartsId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    session_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostProducts(BaseModel):
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostCartProducts(BaseModel):
    cart_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutCartProductsCartId(BaseModel):
    cart_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    category_id: Optional[Union[int, float]]=None
    name: Optional[str]=None
    price: Optional[Any]=None
    stock_quantity: Optional[Union[int, float]]=None

    class Config:
        from_attributes = True



class PostCategories(BaseModel):
    name: Optional[str]=None
    slug: Optional[str]=None

    class Config:
        from_attributes = True



class PutCategoriesId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    slug: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartsIdQueryParams(BaseModel):
    """Query parameter validation for get_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCartsIdQueryParams(BaseModel):
    """Query parameter validation for delete_carts_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCartProductsCartIdQueryParams(BaseModel):
    """Query parameter validation for get_cart_products_cart_id"""
    cart_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteCartProductsCartIdQueryParams(BaseModel):
    """Query parameter validation for delete_cart_products_cart_id"""
    cart_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for get_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteCategoriesIdQueryParams(BaseModel):
    """Query parameter validation for delete_categories_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
