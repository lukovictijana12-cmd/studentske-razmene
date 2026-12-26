<?php
require __DIR__ . '/db.php';

$sql = "
    SELECT
        p.id_prijave,
        s.ime,
        s.prezime,
        s.broj_indeksa,
        pr.naziv_univerziteta,
        pr.grad,
        p.broj_bodova,
        p.status_prijave,
        p.status_dokumentacije
    FROM prijave p
    JOIN studenti s ON s.id_studenta = p.id_studenta
    JOIN programi_razmene pr ON pr.id_programa = p.id_programa
    ORDER BY p.broj_bodova DESC, p.id_prijave DESC
";

$prijave = $pdo->query($sql)->fetchAll();
?>
<!DOCTYPE html>
<html lang="sr">
<head>
    <meta charset="UTF-8">
    <title>Studentske razmene</title>
</head>
<body>
    <h1>Spisak prijava</h1>
    <table border="1" cellpadding="6">
        <thead>
            <tr>
                <th>Student</th>
                <th>Indeks</th>
                <th>Univerzitet</th>
                <th>Bodovi</th>
                <th>Status</th>
                <th>Dokumentacija</th>
            </tr>
        </thead>
        <tbody>
            <?php foreach ($prijave as $p): ?>
                <tr>
                    <td><?= htmlspecialchars($p['ime'] . ' ' . $p['prezime']) ?></td>
                    <td><?= htmlspecialchars($p['broj_indeksa']) ?></td>
                    <td><?= htmlspecialchars($p['naziv_univerziteta']) ?> (<?= htmlspecialchars($p['grad']) ?>)</td>
                    <td><?= (int) $p['broj_bodova'] ?></td>
                    <td><?= htmlspecialchars($p['status_prijave']) ?></td>
                    <td><?= htmlspecialchars($p['status_dokumentacije']) ?></td>
                </tr>
            <?php endforeach; ?>
        </tbody>
    </table>
</body>
</html>