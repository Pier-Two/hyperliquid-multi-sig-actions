import utils

from hyperliquid.utils import constants
from hyperliquid.utils.signing import sign_multi_sig_l1_action_payload, get_timestamp_ms


def main():
    lead_address, authorised_wallet, multi_sig_user, is_mainnet = utils.setup_member(constants.MAINNET_API_URL, file_name="config-1.json")

    response = input("Are you the user who will initiate the transaction? (yes/no): ").strip().lower()

    if response in ["yes", "y"]:
        print(f"Executing as transaction initiator. Setting timestamp to now")
        timestamp = get_timestamp_ms()
    else:
        timestamp = int(input("Please enter the timestamp (e.g., 1757472446488): ").strip())
        print(f"Executing as additional transaction member. Timestamp set to {timestamp}")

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

    # Sign so the leader can collect this signature
    signature = sign_multi_sig_l1_action_payload(
        authorised_wallet,
        action,
        is_mainnet,
        None,
        timestamp,
        None,
        multi_sig_user,
        lead_address,
    )

    print("Signature (to be given to the lead)")
    print(signature)
    print()
    print("Timestamp (to be given to the lead)")
    print(timestamp)
    print()


if __name__ == "__main__":
    main()
