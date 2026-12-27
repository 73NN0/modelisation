{
  description = "Environnement de travail pour Mira : Python (numpy, scipy, opencv, scikit-image) et les outils PDF. Blender vient du système.";

  # Branche de la version NixOS du système (26.05), pas l'alias "nixpkgs" du registre (qui suit
  # l'unstable et a une SDL3 plus récente, incompatible avec le Blender du système : voir le shellHook).
  inputs.nixpkgs.url = "github:NixOS/nixpkgs/nixos-26.05";

  outputs = { self, nixpkgs }:
    let
      system = "x86_64-linux";
      pkgs = import nixpkgs { inherit system; };
      python = pkgs.python3.withPackages (ps: [ ps.numpy ps.scipy ps.opencv4 ps.scikit-image ]);
    in
    {
      devShells.${system}.default = pkgs.mkShell {
        packages = [
          python
          pkgs.pandoc     # outils/pdf.sh
          pkgs.chromium   # outils/pdf.sh : rendu HTML -> PDF
          pkgs.git-lfs    # gros fichiers (.glb, .blend, .mp4, images lourdes) avant GitHub
          pkgs.odin       # atelier/garde : les contrôles de géométrie, hors Python
        ];
        # Blender vient du système (pas un paquet du flake), mais sur cette install NixOS il plante
        # au démarrage ("Failed loading SDL3 library") : sdl2-compat (intégré à Blender) ne retrouve
        # pas libSDL3.so au chargement dynamique, même si SDL3 est bien dans le store. Bug connu de
        # NixOS, pas de ce dépôt. On pointe LD_LIBRARY_PATH sur la lib SDL3 de nixpkgs pour corriger
        # juste ce qu'il faut, sans toucher à la configuration du système.
        shellHook = ''
          export LD_LIBRARY_PATH="${pkgs.sdl3.lib}/lib''${LD_LIBRARY_PATH:+:}$LD_LIBRARY_PATH"
        '';
      };
    };
}
