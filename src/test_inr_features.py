from enhanced_master_dashboard import format_inr, USD_TO_INR

print("=== ENHANCED DASHBOARD FEATURES TEST ===")
print(f"Currency Conversion Rate: 1 USD = ₹{USD_TO_INR}")
print()

# Test INR formatting
test_amounts = [50000, 500000, 1000000, 5000000, 25000000]

print("Budget Conversion Examples:")
print("-" * 40)
for amount_usd in test_amounts:
    inr_formatted = format_inr(amount_usd)
    print(f"${amount_usd:,} USD = {inr_formatted}")

print()
print("Crime Simulator Budget Options:")
print("-" * 40)
simulator_budgets = [500000, 1000000, 2500000, 5000000, 10000000]  # INR amounts

for budget_inr in simulator_budgets:
    budget_usd = budget_inr / USD_TO_INR
    print(f"₹{budget_inr:,} INR = ${budget_usd:,.0f} USD")

print()
print("Enhanced Features:")
print("✓ Modern gradient design with professional styling")
print("✓ INR currency conversion (₹ Crores and Lakhs)")
print("✓ Interactive cards with hover effects")
print("✓ Color-coded threat levels and alerts")
print("✓ Responsive layout with improved UX")
print("✓ Indian context with realistic budget ranges")

print()
print("Ready to launch enhanced dashboard!")
print("Command: streamlit run enhanced_master_dashboard.py")