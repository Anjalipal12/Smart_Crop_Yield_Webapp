"""
Database models package.
"""

# Core
from .user import User, UserRole
from .loan_request import LoanRequest
from .prediction_history import PredictionHistory

# Misc
from .misc import (
    Notification, File, YieldPool, PoolContribution,
    ResourceShare, PoolVote
)

# Disease & Outbreak
from .gews import DiseaseIncident, OutbreakZone, OutbreakAlert
from .disease import MigrationVector, ContainmentZone

# Traceability
from .traceability import SupplyBatch, CustodyLog, QualityGrade, BatchStatus

# Insurance
from .insurance import (
    InsurancePolicy,
    ClaimRequest as LegacyClaim,
    RiskScoreHistory,
    DynamicPremiumLog,
    RiskFactorSnapshot,
)
from .insurance_v2 import (
    CropPolicy, ClaimRequest, PayoutLedger,
    AdjusterNote, ParametricAutoSettlement
)

# Community
from .forum import ForumCategory, ForumThread, PostComment, Upvote, UserReputation
from .knowledge import Question, Answer, KnowledgeVote, Badge, UserBadge, UserExpertise

# Equipment
from .equipment import Equipment, RentalBooking, AvailabilityCalendar, PaymentEscrow

# Farm
from .farm import Farm, FarmMember, FarmAsset, FarmRole

# Alerts & Audit
from .alert import Alert, AlertPreference
from .audit_log import AuditLog, UserSession

# Media
from .media_payload import MediaPayload

# Weather
from .weather import (
    WeatherData, CropAdvisory, AdvisorySubscription,
    RiskTrigger, ClimateTelemetryEvent,
    ForceMajeureAlert, ParametricPolicyTrigger
)

# Sustainability
from .sustainability import (
    CarbonPractice, CreditLedger, AuditRequest,
    CarbonLedger, EmissionSource,
    SustainabilityScore, ESGMarketListing
)

# Procurement
from .procurement import VendorProfile, ProcurementItem, BulkOrder, OrderEvent

# Irrigation
from .irrigation import (
    IrrigationZone, SensorLog, ValveStatus,
    IrrigationSchedule, AquiferLevel, WaterRightsQuota
)

# Processing
from .processing import (
    ProcessingBatch, StageLog, QualityCheck,
    ProcessingStage, SpectralScanData,
    DynamicGradeAdjustment
)

# Machinery
from .machinery import (
    EngineHourLog, MaintenanceCycle, DamageReport,
    RepairOrder, AssetValueSnapshot,
    ComponentWearMap, MaintenanceEscrow
)

# ✅ FIX: IoT Maintenance (ADD THIS)
from .iot_maintenance import MaintenanceLog

# Soil
from .soil_health import (
    SoilTest, FertilizerRecommendation,
    ApplicationLog, RegenerativeFarmingLog,
    CarbonMintEvent
)

# Finance
from .loan_v2 import RepaymentSchedule, PaymentHistory, DefaultRiskScore, CollectionNote
from .financials import FarmBalanceSheet, SolvencySnapshot, ProfitabilityIndex

# Warehouse
from .warehouse import WarehouseLocation, StockItem, StockMovement, ReconciliationLog

# Climate
from .climate import ClimateZone, SensorNode, TelemetryLog, AutomationTrigger

# Labor
from .labor import WorkerProfile, WorkShift, HarvestLog, PayrollEntry, LaborROIHistory

# Logistics
from .logistics_v2 import (
    DriverProfile, DeliveryVehicle, TransportRoute,
    FuelLog, PhytoSanitaryCertificate,
    FreightEscrow, CustomsCheckpoint, GPSTelemetry
)

# Transparency & Barter
from .transparency import ProduceReview, PriceAdjustmentLog
from .barter import BarterTransaction, BarterResource, ResourceValueIndex

# Reliability & Market
from .reliability_log import ReliabilityLog
from .market import ForwardContract, PriceHedgingLog

# Circular Economy
from .circular import WasteInventory, BioEnergyOutput, CircularCredit

# Carbon Escrow
from .carbon_escrow import CarbonTradeEscrow, EscrowAuditLog, CarbonCreditWallet

# Fertigation
from .fertigation_v2 import FieldMicronutrients, NutrientInjectionLog

# Precision Irrigation
from .precision_irrigation import WaterStressIndex, IrrigationValveAutomation, AquiferMonitoring

# Ledger
from .ledger import (
    LedgerAccount, LedgerTransaction, LedgerEntry,
    FXValuationSnapshot, Vault,
    VaultCurrencyPosition, FXRate,
    AccountType, EntryType, TransactionType
)

# Government Schemes
from .government_schemes import GovernmentScheme, SchemeApplication, SchemeReminder