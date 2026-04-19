## 📊 Dataset

This project uses a large-scale financial transaction dataset designed for fraud detection tasks.

- 📦 Size: 6.3+ Million Transactions  
- 🎯 Task: Binary Classification (Fraud / Non-Fraud)  
- 🏦 Domain: Financial Transactions / Mobile Money System  

The dataset contains labeled transaction records where some fraudulent activities were previously flagged by existing detection systems.

---

## 💡 Transaction Types in Dataset

The dataset includes the following types of financial operations:

### 💰 CASH-IN
Increasing account balance by depositing cash through a merchant.

### 💸 CASH-OUT
Withdrawing cash from a merchant, reducing account balance.

### 🏦 DEBIT
Transferring money from mobile money service to a bank account.

### 🛒 PAYMENT
Paying for goods or services, reducing sender balance and increasing receiver balance.

### 🔁 TRANSFER
Sending money to another user through the mobile money platform.

---

## 🧠 Objective

The goal is to build a machine learning model that can:

- Detect fraudulent transactions in real-time
- Identify hidden patterns in financial behavior
- Improve upon existing detection systems using feature engineering
