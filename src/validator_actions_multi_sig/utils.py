import json
import os

import eth_account
from eth_account.signers.local import LocalAccount
from hyperliquid.exchange import Exchange
from hyperliquid.utils import constants

# The outer signer is required to be an authorized user or an agent of the authorized user of the multi-sig user.

def setup_lead(base_url=None, file_name="config.json") -> "tuple[Exchange, LocalAccount, str]":
    config_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(config_path) as f:
        config = json.load(f)
    
    account: LocalAccount = eth_account.Account.from_key(config["outer_signer_key"])
    address = config["outer_signer_address"]

    if address == "":
        address = account.address
    print("Running with outer signer address:", address)

    if address != account.address:
        print("Running with agent address:", account.address)
    
    exchange = Exchange(account, base_url, account_address=address, perp_dexs=None)
    
    authorized_wallet: LocalAccount = eth_account.Account.from_key(config["authorized_user_key"])
    authorized_address = config["authorized_user_address"]
    if authorized_address != authorized_wallet.address:
        print("Error: Authorized Wallet address doesn't match the given authorized address")
        exit()

    multi_sig_address = config["multi_sig_address"]

    return exchange, authorized_wallet, multi_sig_address


def setup_member(base_url=None, file_name="config.json") -> "tuple[str, LocalAccount, str, bool]":
    config_path = os.path.join(os.path.dirname(__file__), file_name)
    with open(config_path) as f:
        config = json.load(f)
    
    lead_address = config["outer_signer_address"]

    print("Running with lead address:", lead_address)
    
    authorized_wallet: LocalAccount = eth_account.Account.from_key(config["authorized_user_key"])
    authorized_address = config["authorized_user_address"]
    if authorized_address != authorized_wallet.address:
        print("Error: Authorized Wallet address doesn't match the given authorized address")
        exit()

    multi_sig_address = config["multi_sig_address"]

    return lead_address, authorized_wallet, multi_sig_address, base_url == constants.MAINNET_API_URL