from database import add_lead, add_customer, add_deal


def seed():
    add_lead("Aana Khan", "ana@example.com", "1234567", "Website", "New", "Ali", "2026-04-01")
    add_lead("Sara Noor", "sara@example.com", "9876543", "LinkedIn", "Contacted", "Zain", "2026-04-02")
    add_lead("Hamza Iqbal", "hamza@example.com", "11123333", "Referral", "Converted", "Ali", "2026-04-03")
    add_lead("Mina Yusuf", "mina@example.com", "44456666", "Instagram", "Lost", "Ahmed", "2026-04-04")

    add_customer("Hamza Iqbal", "TechNova", "hamza@example.com", "Lahore", "2026-04-03")
    add_customer("Fatima Zahra", "SoftEdge", "fatima@example.com", "Karachi", "2026-04-01")
    add_customer("Omar Hassan", "DataCraft", "omar@example.com", "Islamabad", "2026-04-05")

    add_deal(1, 1200.0, "Won", "2026-04-10")
    add_deal(2, 3400.0, "Negotiation", "2026-04-15")
    add_deal(3, 2200.0, "New", "2026-04-20")


if __name__ == "__main__":
    seed()
    print("Sample data inserted successfully.")