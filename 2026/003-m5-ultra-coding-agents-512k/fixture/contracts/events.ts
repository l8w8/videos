export interface MerchantEvent {
  tenant: string;
  id: string;
  capturedAt: string;
  amount: string;
}

export interface DeliveryReceipt {
  id: string;
  attempts: number;
  state: "delivered" | "pending";
}

export interface SettlementRow {
  tenant: string;
  localDay: string;
  amount: string;
}
