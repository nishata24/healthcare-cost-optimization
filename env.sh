#!/bin/bash

export TNS_ADMIN=~/Downloads/oracle_wallet
export PATH=~/oracle/instantclient_19_16:$PATH
export DYLD_LIBRARY_PATH=~/oracle/instantclient_19_16:$DYLD_LIBRARY_PATH


echo "env variables loaded successfully"