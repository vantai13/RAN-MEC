# Brief C3: Azure for Students, which servers can run, 11/12/2026

From Claude for Doan Van Tai. The author asked (11/12/2026): "tôi có tài khoản microsoft sinh viên á, bạn kiểm tra thử có kết nối không và chạy được server nào". You connect and run. Claude checks your files afterwards.

Work only in this folder (`~/papers/r2/p3disc/compute_lane_azure/`). Write outputs in `out/`, raw command logs in `out/logs/`. Do not touch any other folder, GCP, Kaggle, Colab, or the running lanes.

## Known (checked by Claude)
- The Azure CLI is the Windows one at `/mnt/c/Program Files/Microsoft SDKs/Azure/CLI2/wbin/az`, version 2.84.0. It is already logged in.
- One subscription: "Azure for Students", state Enabled. Run `az` from `/tmp`. If a file must be passed to `az`, inline its content, because Windows `az` may not read WSL paths.

## Why
Our research sweeps are CPU-bound Python simulations (`multiprocessing`, no GPU). We want to know which Azure VMs this subscription can run, with how many vCPUs, in which regions near Vietnam, at what price, and how fast they are.

## Tasks
1. **Subscription facts.** Use the subscription ID only inside commands; write at most its last 4 characters.
   - `quotaId` and `spendingLimit`:
     `az rest --method get --url "https://management.azure.com/subscriptions/<id>?api-version=2022-12-01"`
   - The remaining credit, if the CLI can show it. If it cannot, say so; never guess.
2. **Allowed regions.**
   - Run `az policy assignment list`, and record any allowed-locations policy with its list.
   - If there is none, record that.
3. **Quotas** in each allowed region, or if no policy applies, in southeastasia, eastasia, japaneast, koreacentral, centralindia and australiaeast:
   - run `az vm list-usage -l <region>`;
   - record "Total Regional vCPUs" (current/limit), the Spot or low-priority vCPU limit, and the family limits for CPU-heavy families (F/FSv2, Dasv5/Dadsv5, Dv5/Ddsv5, Fasv6, Easv5 and any others that are not 0).
4. **SKU availability.** For CPU-heavy sizes that fit the quota, run `az vm list-skus -l <region> --resource-type virtualMachines` and check `restrictions` (for example NotAvailableForSubscription).
5. **Prices.** Look up the hourly Linux pay-as-you-go price of the candidate sizes from the public Azure Retail Prices API, `https://prices.azure.com/api/retail/prices` with a `$filter` on `armSkuName`, `armRegionName`, `priceType eq 'Consumption'`. Spot prices too, if the Spot quota is above 0.
6. **One test VM:** the largest CPU size that the quota and SKU checks allow (prefer compute-optimized), in the best allowed region near Vietnam.
   - Create a new resource group `p3-azprobe-rg` with tag `purpose=p3-cpu-probe`.
   - Image Ubuntu 24.04 LTS. Use an SSH key generated in `out/` (`ssh-keygen -t ed25519 -N ""`). Do not use `--generate-ssh-keys` and do not touch `~/.ssh`.
   - Run commands with `az vm run-command invoke --command-id RunShellScript`, with no SSH needed:
     - print `nproc`, RAM in GB and the CPU model;
     - run `bench.py` (inline its content), which prints the single-core seconds and the all-core speedup;
     - run a 3-minute all-core loop, one process per core, printing the work done and the UTC start and end.
   - If creation fails (quota, SKU, policy), record the exact error and try the next smaller size, at most 3 attempts in total.
7. **Clean up** right after the measurement:
   - `az group delete -n p3-azprobe-rg --yes`, then confirm `az group exists -n p3-azprobe-rg` returns false.
   - Delete only that group, which this job created. Never touch any other resource group or resource.
   - Total VM lifetime at most 25 minutes.

## Comparison rows (same `bench.py`, already measured)
| Machine | CPUs | RAM GB | single-core s | all-cores speedup |
|---|---|---|---|---|
| Laptop (busy) | 10 | 13.7 | 0.38 | 1.2 |
| GCP n2-highcpu-32 | 32 | 31.4 | 0.43 | 12.1 |
| Kaggle CPU kernel (free, 4 at once worked) | 4 | 31.3 | 0.69 | 1.8 |
| Colab CPU runtime | 2 | 12.7 | 0.78 | 0.7 |

## Hard rules
- **Never print or write:** the e-mail or user name of the account, the tenant ID, the full subscription ID, access tokens, or anything under `~/.azure` or `C:\Users\...\.azure`. Use `--query` to drop those fields.
- Create nothing outside `p3-azprobe-rg`. One VM at most. No GPU sizes.
- Do not change any subscription setting, policy, quota or spending limit, and do not request quota increases.
- Do not call the `claude` CLI. Do not claim a number you did not see in a command output.

## Output `out/REPORT.md` (Vietnamese, short)
- the subscription facts;
- the allowed regions;
- a quota table (region × total vCPU, Spot, the families above);
- the sizes that can run, with vCPU, RAM and price per hour;
- the benchmark row added to the comparison table;
- how many such VMs could run at once under the quota;
- resources created and deleted;
- failures with their exact messages.

Final message in Vietnamese: 5–8 lines.
