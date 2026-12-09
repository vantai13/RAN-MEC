# Claude Code · Kiểm lại phiên VS Code

Người phụ trách **Doan Van Tai**, 07/12/2026.

- VS Code có extension Anthropic Claude Code 2.1.337 trên cả WSL và Windows. Binary đi kèm extension WSL báo `loggedIn=true`, `authMethod=claude.ai`, `apiProvider=firstParty`, `subscriptionType=pro`. Binary Windows cài qua PATH cho cùng kết quả. Không yêu cầu người dùng đăng nhập lại.
- Lỗi `Not logged in` của lượt trước xuất hiện khi chạy bằng `--bare`. Theo tài liệu Anthropic, chế độ này bỏ qua OAuth và keychain. Lỗi đó không xác định trạng thái đăng nhập của phiên thường. [Claude Code headless](https://code.claude.com/docs/en/headless#start-faster-with-bare-mode)
- Đã retry bằng chính binary của extension VS Code WSL, phiên thường với tools rỗng và cấu hình MCP rỗng. Context SYS2 gồm mô hình, bench chính, phạm vi 120 m và independent audit. [Brief](compact_context_final.txt)
- Phiên thường bằng binary VS Code WSL đã trả phản biện hoàn chỉnh, exit 0. Model ghi trong kết quả là `claude-sonnet-5-5`, thời gian 124,0 giây. Probe WSL qua `--safe-mode` cũng trả đúng `AUTH_OK`. [Phản biện](CLAUDE_REVIEW.md)
- Probe bằng binary của extension VS Code Windows đã kết nối đến kiểm xác thực nhưng bị từ chối vì phiên hết hạn và không thể gia hạn. Kết quả này áp dụng cho binary Windows đã thử. WSL dùng được. [Probe Windows](vscode_windows_probe_retry.log)
