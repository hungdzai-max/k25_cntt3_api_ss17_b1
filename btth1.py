from sqlalchemy import Column, Integer, String, Float, ForeignKey, Table
from sqlalchemy.orm import declarative_base, relationship

Base = declarative_base()

# ==========================
# Bảng trung gian N-N
# ==========================
pack_truck = Table(
    "pack_truck",
    Base.metadata,

    Column(
        "package_id",
        Integer,
        ForeignKey("packages.id"),
        primary_key=True
    ),

    Column(
        "truck_id",
        Integer,
        ForeignKey("trucks.id"),
        primary_key=True
    )
)


# ==========================
# Warehouse
# Quan hệ 1 - N với Package
# ==========================
class Warehouse(Base):
    __tablename__ = "warehouses"

    id = Column(Integer, primary_key=True)
    warehouse_name = Column(String(100), nullable=False)
    location = Column(String(200), nullable=False)

    packages = relationship(
        "Package",
        back_populates="warehouse"
    )


# ==========================
# Package
# Thuộc:
# - 1 Warehouse
# - 1 BillOfLading
# - nhiều Truck
# ==========================
class Package(Base):
    __tablename__ = "packages"

    id = Column(Integer, primary_key=True)

    package_code = Column(
        String(100),
        unique=True,
        nullable=False
    )

    weight = Column(Float, nullable=False)

    warehouse_id = Column(
        Integer,
        ForeignKey("warehouses.id")
    )

    warehouse = relationship(
        "Warehouse",
        back_populates="packages"
    )

    bill_of_lading = relationship(
        "BillOfLading",
        back_populates="package",
        uselist=False
    )

    trucks = relationship(
        "Truck",
        secondary=pack_truck,
        back_populates="packages"
    )


# ==========================
# Bill Of Lading
# Quan hệ 1 - 1
# ==========================
class BillOfLading(Base):
    __tablename__ = "bill_of_ladings"

    id = Column(Integer, primary_key=True)

    tracking_number = Column(
        String(100),
        nullable=False
    )

    shipping_status = Column(
        String(50),
        nullable=False
    )

    package_id = Column(
        Integer,
        ForeignKey("packages.id"),
        unique=True
    )

    package = relationship(
        "Package",
        back_populates="bill_of_lading"
    )


# ==========================
# Truck
# Quan hệ N - N với Package
# ==========================
class Truck(Base):
    __tablename__ = "trucks"

    id = Column(Integer, primary_key=True)

    license_plate = Column(
        String(50),
        nullable=False
    )

    packages = relationship(
        "Package",
        secondary=pack_truck,
        back_populates="trucks"
    )