import qrcode
upi_id= input("Enter UPI ID: ")
receiver_name= input("Enter Receiver Name: ")
amount= input("Enter Amount (Leave blank if not fixed): ")
note= input("Enter Payment Note: ")

# UPI Link
upi_link=(
    f"upi://pay?"
    f"pa={upi_id}"
    f"&pn={receiver_name}"
    f"&am={amount}"
    f"&cu=INR"
    f"&tn={note}"
)

# Generate QR
qr=qrcode.make(upi_link)

# Save QR
file_name="UPI_Payment_QR.png"
qr.save(file_name)

print("\nQR Code Generated Successfully!")
print(f"Saved as:{file_name}")

# Show QR
qr.show()