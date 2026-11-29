R=/srv/flashticket-rca/rca
sudo -n sh -c "sha256sum $R/hoi-quy-t076/*/method-output-*.json $R/hoi-quy-sau-don/*/method-output-*.json 2>&1; ls $R/hoi-quy-t076/*"
