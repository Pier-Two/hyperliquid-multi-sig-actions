import utils
import ast

from hyperliquid.utils import constants
from hyperliquid.utils.signing import sign_multi_sig_l1_action_payload

def address_to_bytes(address):
    return bytes.fromhex(address[2:] if address.startswith("0x") else address)

def main():
    exchange, authorised_wallet, multi_sig_user = utils.setup_lead(constants.MAINNET_API_URL, file_name="config.json")
    print(f"Running with multi-sig address: {multi_sig_user}")

    # Paste the given timestamp from the member
    timestamp = int(input("Please enter the timestamp (e.g., 1757472446488): ").strip())
    print(f"Executing as lead transaction member. Timestamp set to {timestamp}")

    # The vote action (manually change for now)
    action = {
        "type": "validatorL1Vote",
        "D": "NEAR"
    }

    print("\nSigning Action")
    print(action)
    print()

    signatures = []

    # Sign so the leader can collect this signature
    signature = sign_multi_sig_l1_action_payload(
        authorised_wallet,
        action,
        exchange.base_url == constants.MAINNET_API_URL,
        None,
        timestamp,
        None,
        multi_sig_user,
        exchange.account_address,
    )
    signatures.append(signature)

    # Paste the given signature from the member
    member_sig = ast.literal_eval(input("Please enter the signature: ").strip())
    signatures.append(member_sig)

    print("Signatures")
    print(signatures)
    print()

    # Execute the multi-sig action with all collected signatures
    # This will only succeed if enough valid signatures are provided
    multi_sig_result = exchange.multi_sig(multi_sig_user, action, signatures, timestamp)
    
    print()
    print(multi_sig_result)


if __name__ == "__main__":
    main()
