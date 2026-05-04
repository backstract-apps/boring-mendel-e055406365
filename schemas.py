from pydantic import BaseModel,Field,field_validator

import datetime

import uuid

from typing import Any, Dict, List,Optional,Tuple,Union

import re

class Users(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    telegram_chat_id: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    telegram_chat_id: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Products(BaseModel):
    name: Optional[str]=None
    price: Optional[float]=None
    category: Optional[str]=None
    age_range_min: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadProducts(BaseModel):
    name: Optional[str]=None
    price: Optional[float]=None
    category: Optional[str]=None
    age_range_min: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class Orders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None


class ReadOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[float]=None
    status: Optional[str]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True


class OrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None
    price: Optional[float]=None


class ReadOrderItems(BaseModel):
    order_id: int
    product_id: int
    quantity: Optional[Union[int, float]]=None
    price: Optional[float]=None
    class Config:
        from_attributes = True


class Reviews(BaseModel):
    product_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None


class ReadReviews(BaseModel):
    product_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[Any]=None
    class Config:
        from_attributes = True




class PostProducts(BaseModel):
    name: Optional[str]=None
    price: Optional[Any]=None
    category: Optional[str]=None
    age_range_min: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutProductsId(BaseModel):
    id: Union[int, float] = Field(...)
    name: Optional[str]=None
    price: Optional[Any]=None
    category: Optional[str]=None
    age_range_min: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostUsers(BaseModel):
    email: Optional[str]=None
    password: Optional[str]=None
    telegram_chat_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutUsersId(BaseModel):
    id: Union[int, float] = Field(...)
    email: Optional[str]=None
    password: Optional[str]=None
    telegram_chat_id: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrderItems(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PutOrderItemsOrderId(BaseModel):
    order_id: Union[int, float] = Field(...)
    product_id: Union[int, float] = Field(...)
    quantity: Optional[Union[int, float]]=None
    price: Optional[Any]=None

    class Config:
        from_attributes = True



class PostReviews(BaseModel):
    product_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutReviewsId(BaseModel):
    id: Union[int, float] = Field(...)
    product_id: Optional[Union[int, float]]=None
    user_id: Optional[Union[int, float]]=None
    rating: Optional[Union[int, float]]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostOrders(BaseModel):
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PutOrdersId(BaseModel):
    id: Union[int, float] = Field(...)
    user_id: Optional[Union[int, float]]=None
    total_amount: Optional[Any]=None
    status: Optional[str]=None
    created_at_dt: Optional[str]=None

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserLogin(BaseModel):
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



class PostPlatformAuthPackageMaysonAuthUserRegister(BaseModel):
    telegram_chat_id: str = Field(..., max_length=100)
    email: str = Field(..., max_length=100)
    password: str = Field(..., max_length=100)

    class Config:
        from_attributes = True



# Query Parameter Validation Schemas

class GetProductsIdQueryParams(BaseModel):
    """Query parameter validation for get_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteProductsIdQueryParams(BaseModel):
    """Query parameter validation for delete_products_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetUsersIdQueryParams(BaseModel):
    """Query parameter validation for get_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteUsersIdQueryParams(BaseModel):
    """Query parameter validation for delete_users_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrderItemsOrderIdQueryParams(BaseModel):
    """Query parameter validation for get_order_items_order_id"""
    order_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class DeleteOrderItemsOrderIdQueryParams(BaseModel):
    """Query parameter validation for delete_order_items_order_id"""
    order_id: Optional[Union[int, float]] = Field(None)

    class Config:
        populate_by_name = True


class GetReviewsIdQueryParams(BaseModel):
    """Query parameter validation for get_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class GetOrdersIdQueryParams(BaseModel):
    """Query parameter validation for get_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteReviewsIdQueryParams(BaseModel):
    """Query parameter validation for delete_reviews_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True


class DeleteOrdersIdQueryParams(BaseModel):
    """Query parameter validation for delete_orders_id"""
    id: int = Field(..., ge=1, description="Id")

    class Config:
        populate_by_name = True
