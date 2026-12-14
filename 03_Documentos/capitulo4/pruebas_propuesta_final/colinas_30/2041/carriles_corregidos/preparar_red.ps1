$ErrorActionPreference = 'Stop'
Push-Location $PSScriptRoot
try {
    $original = '../con_avenida/red.net.xml'
    & netconvert -s $original -x carriles.con.xml -o costanera.net.xml --offset.disable-normalization true --geometry.avoid-overlap false --no-turnarounds true --junctions.corner-detail 5 --junctions.limit-turn-speed 5.5 --internal-junctions.vehicle-width 3 --rectangular-lane-cut false *> netconvert.log
    if ($LASTEXITCODE) { throw (Get-Content -Raw netconvert.log) }

    [xml]$old = Get-Content -Raw $original
    [xml]$new = Get-Content -Raw costanera.net.xml
    $id = $old.SelectSingleNode("//connection[@from='av_proyeccion_salida'][@tl]").GetAttribute('tl')
    $oldProgram = $old.SelectSingleNode("//tlLogic[@id='$id']")
    $newProgram = $new.SelectSingleNode("//tlLogic[@id='$id']")
    $oldByMovement = @{}
    foreach ($turn in $old.SelectNodes("//connection[@tl='$id']")) {
        $lane = $turn.fromLane
        if ($turn.from -eq 'semaforo_caminoreal_costanera' -and $turn.to -eq 'av_proyeccion_entrada') { $lane = '1' }
        $oldByMovement["$($turn.from)|$lane|$($turn.to)|$($turn.toLane)"] = [int]$turn.linkIndex
    }
    $newTurns = @($new.SelectNodes("//connection[@tl='$id']"))
    $oldIndexByNew = @{}
    foreach ($turn in $newTurns) {
        $key = "$($turn.from)|$($turn.fromLane)|$($turn.to)|$($turn.toLane)"
        if (!$oldByMovement.ContainsKey($key)) { throw "Movimiento sin fase original: $key" }
        $oldIndexByNew[[int]$turn.linkIndex] = $oldByMovement[$key]
    }
    if ($oldIndexByNew.Count -ne $oldByMovement.Count) { throw 'Cambió la cantidad de señales en Camino Real.' }
    foreach ($phase in @($newProgram.SelectNodes('phase'))) { [void]$newProgram.RemoveChild($phase) }
    foreach ($phase in $oldProgram.SelectNodes('phase')) {
        $clone = $new.ImportNode($phase,$true)
        $state = for ($i=0; $i -lt $oldIndexByNew.Count; $i++) { $phase.state[$oldIndexByNew[$i]] }
        $clone.SetAttribute('state',(-join $state))
        [void]$newProgram.AppendChild($clone)
    }
    foreach ($node in @($new.SelectNodes('/net/tlLogic')) | Where-Object id -ne $id) {
        $nodeId = $node.id
        $prev = $old.SelectSingleNode("//tlLogic[@id='$nodeId' and @programID='$($node.programID)']")
        if ($prev -and ($prev.OuterXml -ne $node.OuterXml)) {
            $before = @($old.SelectNodes("//connection[@tl='$nodeId']") | ForEach-Object {"$($_.from)|$($_.to)|$($_.fromLane)|$($_.toLane)|$($_.linkIndex)"})
            $after = @($new.SelectNodes("//connection[@tl='$nodeId']") | ForEach-Object {"$($_.from)|$($_.to)|$($_.fromLane)|$($_.toLane)|$($_.linkIndex)"})
            if (@(Compare-Object $before $after).Count) { throw "Cambio de índices fuera de Camino Real: $nodeId" }
            [void]$node.ParentNode.ReplaceChild($new.ImportNode($prev,$true),$node)
        }
    }
    $new.Save((Join-Path $PWD 'costanera.net.xml'))
}
finally { Pop-Location }
