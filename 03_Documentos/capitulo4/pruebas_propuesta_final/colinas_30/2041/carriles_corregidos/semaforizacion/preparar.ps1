$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    foreach ($green in 26,28) {
        [xml]$network = Get-Content -Raw '../costanera.net.xml'
        $turn = $network.SelectSingleNode("//connection[@from='semaforo_caminoreal_costanera'][@tl]")
        $program = $network.SelectSingleNode("//tlLogic[@id='$($turn.tl)']")
        $phases = @($program.SelectNodes('phase'))
        if (($phases | ForEach-Object duration) -join ',' -ne '28,3,1,20,3,1,22,3,1') { throw 'El ciclo base cambió.' }
        $fa = $network.SelectSingleNode("//connection[@from='semaforo_caminoreal_FA'][@tl]")
        if ($phases[0].state[[int]$fa.linkIndex] -cne 'G' -or $phases[6].state[[int]$turn.linkIndex] -cne 'G') {
            throw 'No coincide el orden de las fases de Fuerzas Armadas y Costanera.'
        }
        $phases[0].SetAttribute('duration',[string](50-$green))
        $phases[6].SetAttribute('duration',[string]$green)
        $folder = Join-Path $PWD "verde_$green"
        New-Item -ItemType Directory -Force $folder | Out-Null
        $network.Save((Join-Path $folder 'costanera.net.xml'))
    }
}
finally { Pop-Location }
