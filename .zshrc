# ============================================================
# MERGED .zshrc
# PC .zshrc + 42 / goinfre setup
# ============================================================

# -------------------------
# PATH
# -------------------------
export PATH="$HOME/.local/bin:$PATH"

# scrcpy path, only if folder exists
export SCRCPY_DIR="/goinfre/abenich/scrcpy/scrcpy-linux-x86_64-v4.0"
if [ -d "$SCRCPY_DIR" ]; then
	export PATH="$SCRCPY_DIR:$PATH"
fi

# -------------------------
# OH MY ZSH
# -------------------------
# Use /goinfre at 42, otherwise use normal PC location
if [ -d "/goinfre/$USER" ] || mkdir -p "/goinfre/$USER" 2>/dev/null; then
	export ZSH="/goinfre/$USER/oh-my-zsh"
else
	export ZSH="$HOME/.oh-my-zsh"
fi

install_omz() {
	local zsh_parent
	zsh_parent="$(dirname "$ZSH")"
	mkdir -p "$zsh_parent" 2>/dev/null

	if [ ! -d "$ZSH" ]; then
		echo "Installing Oh My Zsh..."
		git clone --depth=1 https://github.com/ohmyzsh/ohmyzsh.git "$ZSH" || return 1
	fi

	if [ ! -d "$ZSH/custom/plugins/zsh-autosuggestions" ]; then
		git clone --depth=1 https://github.com/zsh-users/zsh-autosuggestions \
			"$ZSH/custom/plugins/zsh-autosuggestions"
	fi

	if [ ! -d "$ZSH/custom/plugins/zsh-syntax-highlighting" ]; then
		git clone --depth=1 https://github.com/zsh-users/zsh-syntax-highlighting \
			"$ZSH/custom/plugins/zsh-syntax-highlighting"
	fi
}

install_omz

ZSH_THEME="robbyrussell"

plugins=(
	git
	zsh-autosuggestions
	zsh-syntax-highlighting
)

if [ -f "$ZSH/oh-my-zsh.sh" ]; then
	source "$ZSH/oh-my-zsh.sh"
fi

# -------------------------
# ALIASES FROM YOUR PC
# -------------------------
alias mini='~/mini-moulinette/mini-moul.sh'
alias codep="$HOME/apps/vscode/code"
alias audiop="$HOME/Downloads/1/bin/AudioRelay"
alias lock="$HOME/.local/bin/ft_lock"

# -------------------------
# FACETRAIN / FACELOCK
# -------------------------
alias lock_old="/goinfre/$USER/facelock-venv/bin/python ~/.config/tg-lock-bot/keyy_face_unlock.py"
alias lock_dl="/goinfre/$USER/facelock-venv-dl/bin/python /goinfre/$USER/facelock-dl/keyy_face_unlock_dl.py"
alias ft_lock1="$HOME/.local/bin/ft_lock1"



# ============================================================
# VS CODE PORTABLE FOR 42
# ============================================================

export VSCODE_DIR="/goinfre/$USER/vscode"
export VSCODE_DATA="/goinfre/$USER/vscode-data"
export VSCODE_EXT="/goinfre/$USER/vscode-extensions"

# Persistent settings outside goinfre
export VSCODE_SETTINGS_DIR="$HOME/Documents/setting/vs_setting"
export VSCODE_SETTINGS="$VSCODE_SETTINGS_DIR/settings.json"

# ------------------------------------------------------------
# INSTALL / CONFIGURE VS CODE
# ------------------------------------------------------------
install_code42() {
	local base="/goinfre/$USER"
	local current_settings="$VSCODE_DATA/User/settings.json"
	local archive="$base/vscode.tar.gz"
	local extracted="$base/VSCode-linux-x64"
	local ext
	local failed=0

	# -------------------------
	# CREATE DIRECTORIES
	# -------------------------
	mkdir -p "$base" || return 1
	mkdir -p "$VSCODE_DATA/User" || return 1
	mkdir -p "$VSCODE_EXT" || return 1
	mkdir -p "$VSCODE_SETTINGS_DIR" || return 1

	# -------------------------
	# INSTALL VS CODE
	# -------------------------
	if [[ ! -x "$VSCODE_DIR/code" || ! -x "$VSCODE_DIR/bin/code" ]]; then
		echo "Installing VS Code..."

		# Download without changing current working directory
		if ! wget -q --show-progress \
			--tries=3 \
			--timeout=30 \
			"https://update.code.visualstudio.com/latest/linux-x64/stable" \
			-O "$archive"; then
			echo "VS Code download failed."
			rm -f "$archive"
			return 1
		fi

		# Extract into goinfre
		rm -rf "$extracted"

		if ! tar -xzf "$archive" -C "$base"; then
			echo "VS Code archive corrupted."
			rm -f "$archive"
			rm -rf "$extracted"
			return 1
		fi

		rm -f "$archive"

		if [[ ! -x "$extracted/code" || ! -x "$extracted/bin/code" ]]; then
			echo "VS Code executable not found."
			rm -rf "$extracted"
			return 1
		fi

		# Replace incomplete installation
		rm -rf "$VSCODE_DIR"
		mv "$extracted" "$VSCODE_DIR" || return 1

		echo "VS Code installed successfully."
	fi

	# -------------------------
	# PERSISTENT SETTINGS
	# -------------------------
	# Create settings only once.
	# Existing settings are never overwritten.

	if [[ ! -e "$VSCODE_SETTINGS" ]]; then

		if [[ -f "$current_settings" ]]; then
			# Preserve existing settings
			cp -L "$current_settings" "$VSCODE_SETTINGS" || return 1
		else
			# First installation: default settings
			cat > "$VSCODE_SETTINGS" << 'JSON'
{
	"editor.insertSpaces": true,
	"editor.detectIndentation": false,
	"editor.tabSize": 4,
	"files.autoSave": "afterDelay",
	"files.autoSaveDelay": 1000,
	"terminal.integrated.defaultProfile.linux": "zsh",
	"python.analysis.typeCheckingMode": "basic",
	"C_Cpp.clang_format_fallbackStyle": "WebKit",
	"git.openRepositoryInParentFolders": "never",
	"[python]": {
		"editor.insertSpaces": true,
		"editor.tabSize": 4,
		"editor.detectIndentation": false
	}
}
JSON
		fi
	fi

	# Ensure the persistent settings file exists
	if [[ ! -f "$VSCODE_SETTINGS" ]]; then
		echo "Error: persistent settings file is missing."
		return 1
	fi

	# -------------------------
	# SYMBOLIC LINK
	# -------------------------
	# VS Code reads/writes the persistent file directly.

	if [[ -d "$current_settings" && ! -L "$current_settings" ]]; then
		echo "Error: settings.json is a directory."
		return 1
	fi

	if [[ "$(readlink "$current_settings" 2>/dev/null)" != "$VSCODE_SETTINGS" ]]; then
		rm -f "$current_settings" || return 1
		ln -s "$VSCODE_SETTINGS" "$current_settings" || return 1
	fi

	# -------------------------
	# INSTALL EXTENSIONS
	# -------------------------
	local -a extensions=(
		openai.chatgpt
		ms-python.python
		ms-python.vscode-pylance
		ms-python.flake8
		ms-python.black-formatter
		ms-python.debugpy
		ms-vscode.cpptools
		ms-vscode.cpptools-extension-pack
		Codeium.codeium
		esbenp.prettier-vscode
		eamodio.gitlens
		usernamehw.errorlens
		PKief.material-icon-theme
		christian-kohler.path-intellisense
		formulahendry.code-runner
	)

	# Check actual installed extensions, not a marker file
	local installed_extensions
	installed_extensions="$(
		"$VSCODE_DIR/bin/code" \
			--user-data-dir "$VSCODE_DATA" \
			--extensions-dir "$VSCODE_EXT" \
			--list-extensions 2>/dev/null
	)" || return 1

	for ext in "${extensions[@]}"; do
		if print -r -- "$installed_extensions" | grep -Fxiq -- "$ext"; then
			continue
		fi

		echo "Installing extension: $ext"

		if ! "$VSCODE_DIR/bin/code" \
			--user-data-dir "$VSCODE_DATA" \
			--extensions-dir "$VSCODE_EXT" \
			--install-extension "$ext"; then
			echo "Failed to install: $ext"
			failed=1
		fi
	done

	if [[ "$failed" -ne 0 ]]; then
		echo "Some extensions could not be installed."
	fi

	return 0
}

# ------------------------------------------------------------
# LAUNCH VS CODE
# ------------------------------------------------------------
unalias code42 2>/dev/null

code42() {
	install_code42 || return 1

	# Open current directory if no arguments were provided
	if [[ $# -eq 0 ]]; then
		set -- .
	fi

	"$VSCODE_DIR/code" \
		--disable-gpu \
		--disable-software-rasterizer \
		--user-data-dir="$VSCODE_DATA" \
		--extensions-dir="$VSCODE_EXT" \
		"$@"
}

# ------------------------------------------------------------
# CODE ALIAS
# ------------------------------------------------------------
if [[ -d "/goinfre/$USER" ]]; then
	unalias code 2>/dev/null
	alias code="code42"
elif ! command -v code >/dev/null 2>&1 && [[ -x "$HOME/apps/vscode/code" ]]; then
	alias code="codep"
fi


# -------------------------
# OTHER
# -------------------------
alias l='bash ~/Desktop/cleanV2.sh'

# -------------------------
# HISTORY
# -------------------------
HISTSIZE=1000
SAVEHIST=1000
HISTFILE=~/.zsh_history
setopt histignorealldups sharehistory

# -------------------------
# KEYBINDINGS
# -------------------------
bindkey -e

# -------------------------
# TAILSCALE NO-ROOT
# -------------------------
export TAILSCALE_USER_DIR="/goinfre/abenich/tailscale-user"
export TAILSCALE_BIN="$TAILSCALE_USER_DIR/tailscale_1.98.4_amd64/tailscale"
export TAILSCALE_SOCKET="$TAILSCALE_USER_DIR/tailscaled.sock"

alias tailscale-status="$TAILSCALE_BIN --socket=$TAILSCALE_SOCKET status"
alias tailscale-ip="$TAILSCALE_BIN --socket=$TAILSCALE_SOCKET ip"
alias tailscale-on="$TAILSCALE_BIN --socket=$TAILSCALE_SOCKET up --accept-routes=false"
alias tailscale-off="$TAILSCALE_BIN --socket=$TAILSCALE_SOCKET down"
alias solimarnas-on="~/Desktop/tailscale-control.sh"
alias solimarnas-off="~/Desktop/tailscale-control.sh"

# -------------------------
# TEAMVIEWER FULL CLIENT
# -------------------------
alias teamviewer="/goinfre/abenich/teamviewer-full/teamviewer/teamviewer"
alias teamviewer-full="/goinfre/abenich/teamviewer-full/teamviewer/teamviewer"
alias teamviewerfull="/goinfre/abenich/teamviewer-full/teamviewer/teamviewer"

# AutoCAD Web in goinfre
alias autocad='/goinfre/abenich/autocad-web/bin/autocad-web'

alias francinette=/goinfre/abenich/francinette/tester.sh
alias paco=/goinfre/abenich/francinette/tester.sh

# -------------------------
# GIT COMMANDS
# -------------------------
push() {
	git add . &&
	git commit -m "$(date +'%d/%m')" &&
	git push
}

# -------------------------
# CLOUDFLARED
# -------------------------

CLOUDFLARED_DIR="/goinfre/$USER/cloudflared"
CLOUDFLARED_BIN="$CLOUDFLARED_DIR/cloudflared"

export PATH="$CLOUDFLARED_DIR:$PATH"

install_cloudflared() {
    local dir="$CLOUDFLARED_DIR"
    local bin="$CLOUDFLARED_BIN"
    local tmp
    local arch
    local url

    # Skip if already installed and working
    if [[ -x "$bin" ]] && "$bin" --version >/dev/null 2>&1; then
        return 0
    fi

    # Only install in interactive terminals
    [[ -o interactive ]] || return 0

    # Check required commands
    if ! command -v curl >/dev/null 2>&1; then
        echo "Cloudflared: curl is required."
        return 1
    fi

    # Detect architecture
    arch="$(uname -m)"

    case "$arch" in
        x86_64)
            url="https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-amd64"
            ;;
        aarch64|arm64)
            url="https://github.com/cloudflare/cloudflared/releases/latest/download/cloudflared-linux-arm64"
            ;;
        *)
            echo "Cloudflared: unsupported architecture ($arch)."
            return 1
            ;;
    esac

    # Create directory
    if ! mkdir -p "$dir"; then
        echo "Cloudflared: cannot create $dir"
        return 1
    fi

    # Prevent simultaneous installations
    local lock="$dir/.install.lock"

    if ! mkdir "$lock" 2>/dev/null; then
        echo "Cloudflared: installation already in progress."
        return 1
    fi

    echo "Cloudflared not found. Installing in Goinfre..."

    # Unique temporary file
    tmp="$(mktemp "$dir/.cloudflared.XXXXXX")" || {
        rmdir "$lock" 2>/dev/null
        return 1
    }

    # Download, verify and install
    if curl -fLsS --retry 2 \
        --connect-timeout 5 \
        --max-time 60 \
        "$url" -o "$tmp" &&
       chmod +x "$tmp" &&
       "$tmp" --version >/dev/null 2>&1 &&
       mv -f "$tmp" "$bin"; then

        echo "Cloudflared installed successfully."
    else
        echo "Cloudflared installation failed."
        rm -f "$tmp"
        rmdir "$lock" 2>/dev/null
        return 1
    fi

    rmdir "$lock" 2>/dev/null
    return 0
}

install_cloudflared
#-------------
#SCREENSHOT
#--------------
gsettings set org.gnome.shell.keybindings show-screenshot-ui "['Pause']"
