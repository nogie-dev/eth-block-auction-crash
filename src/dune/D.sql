-- D. Only parties to B and C observations. Never merge identities from this lookup.
WITH wanted(address) AS (VALUES
    (0x149b41b1e4c00b5f9aa34b14fd9f84cfd2f014e5),
    (0x22330d953ae5b6e67cb0251cb55fdaa0f6b00005),
    (0x22cb221cae98d6097082c80158b1472c45fed729),
    (0x3038400cb371731a6dc4882920c5a274cc9ba923),
    (0x41675c099f32341bf84bfc5382af534df5c7461a),
    (0x4838b106fce9647bdf1e7877bf73ce8b0bad5f97),
    (0x68e856ba729ba60d71c615257d002d97678aa3c9),
    (0x6cdc112445e144c6e928d6eeecfd4fe00019e737),
    (0x6f113bd9dc35f85cc413b4fd8827629323d9bf44),
    (0x7e8f8451dab2c0170d93f95f544f00ed9f733523),
    (0x820732f80aa3c373c03d33e2db793d8576df9081),
    (0x889134f39133933c5545b758222004ea68876e70),
    (0x8d64d775efe48c75d5dff5b3e7f58c6f384a1e05),
    (0x8e9344c213307b50962b5e932c532f7362bb9ab2),
    (0x8eb0a0edd2414e10799fa34098304b41d56412b1),
    (0x900011855fd531eb109eb510ef57e75dfdd10c7e),
    (0x94002041773fa71b61f6b9fa35c3d5933ae7ccf8),
    (0x94b1f9f2666638da7440698d74f9d54e2683c5cf),
    (0x979159f671779a9be573c8a1217ddbe9990e24f9),
    (0xa2727530e267fee8b788ec897161fe45f2625c20),
    (0xabd200536588e5498236852bcdd06866f99ca990),
    (0xbef7b36845ca31045e86d0b46dbcac4e6752a9ce),
    (0xcea67d35f2d5361a73d2a02aa8c7a4eafb93dcb5),
    (0xcfc44b5908323e84f4fe234ebb96a283c44f1ee6),
    (0xd51ba7fd5f55d38990af073f0b3da74cbd9ab6ff),
    (0xdadb0d80178819f2319190d340ce9a924f783711),
    (0xe476367785bc9dcec25d415201e191d22f75f286),
    (0xf915f736054571a74c33c30688f361703d1be17b),
    (0xfeeeeee0e9c10f0484111144ba82788e0b550d91),
    (0xfeeeeee44046c3f61a8cc081e0918ef0de0a7ffc),
    (0xfeeeeeeaea9b3ce71ce8a252aaa11d2dc439cc69)
), creates AS (
    SELECT c.address,c.block_time,c.block_number,c.tx_hash,c."from" AS deployer
    FROM ethereum.creation_traces c JOIN wanted w ON c.address=w.address
    WHERE c.block_number<=26559934
), labels AS (
    SELECT address,name,category,source,model_name,created_at,updated_at
    FROM labels.addresses WHERE blockchain='ethereum' AND address IN (SELECT address FROM wanted)
), owners AS (
    SELECT a.address,a.owner_key,d.name AS entity,a.source AS owner_source,a.source_website,
           a.created_at AS owner_created,a.updated_at AS owner_updated
    FROM labels.owner_addresses a LEFT JOIN labels.owner_details d ON a.owner_key=d.owner_key
    WHERE a.blockchain='ethereum' AND a.address IN (SELECT address FROM wanted)
)
SELECT w.address,c.block_time,c.block_number,c.tx_hash,c.deployer,
       l.name,l.category,l.source,l.model_name,l.created_at,l.updated_at,
       o.owner_key,o.entity,o.owner_source,o.source_website,o.owner_created,o.owner_updated
FROM wanted w LEFT JOIN creates c ON c.address=w.address
LEFT JOIN labels l ON l.address=w.address LEFT JOIN owners o ON o.address=w.address
ORDER BY w.address,c.block_number,l.name,l.source,o.owner_key
