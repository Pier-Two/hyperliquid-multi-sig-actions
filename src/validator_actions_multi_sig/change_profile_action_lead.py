import utils, ast

from hyperliquid.utils import constants
from hyperliquid.utils.signing import sign_multi_sig_l1_action_payload

def main():
    exchange, authorised_wallet, multi_sig_user = utils.setup_lead(constants.TESTNET_API_URL, file_name="config.json")

    # Paste the given timestamp from the member
    timestamp = int(input("Please enter the timestamp (e.g., 1757472446488): ").strip())
    print(f"Executing as lead transaction member. Timestamp set to {timestamp}")

    # Action to be filled in
    action = {
        "type": "CValidatorAction",
        "changeProfile": {
            "node_ip": {"Ip": ""},
            "name": "",
            "description": "Powering Liquid Staking on Hyperliquid",
            "unjailed": True,
            "disable_delegations": False,
            "commission_bps": 0,
            "signer": None,
        },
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
