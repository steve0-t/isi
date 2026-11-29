{
  description = "Flake java and c environment";

  inputs = {
    nixpkgs.url = "nixpkgs/nixos-25.05";
    nixpkgs-unstable.url = "nixpkgs/nixos-unstable";
  };

  outputs = {
    self,
    nixpkgs,
    nixpkgs-unstable,
    ...
  }: let
    system = "x86_64-linux";
    pkgs = nixpkgs.legacyPackages.${system};
    pkgs-unstable = nixpkgs-unstable.legacyPackages.${system};

    micropython-nightly = pkgs.micropython.overrideAttrs (old: {
      src = pkgs.fetchFromGitHub {
        owner = "micropython";
        repo = "micropython";
        tag = "v1.29.0";
        hash = "sha256-eTp7XuVG5X/2WlwDzB8e85YXUd1LIHLwm7VhGHsXPY4=";
        fetchSubmodules = true;
        postFetch = ''
          rm -rf $out/lib/pico-sdk/lib/{tinyusb,lwip,btstack}
        '';
      };
    });
  in {
    devShells.${system}.default = pkgs.mkShell {
      packages = with pkgs; [
        python313Packages.scikit-learn
        python313Packages.numpy
        python313Packages.pandas
        python313Packages.tkinter
        python313Packages.matplotlib
      ];
    };
  };
}
